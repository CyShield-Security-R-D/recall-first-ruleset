"""Run opengrep/semgrep with explicit per-target scan states and content-addressed caching.

Why this module exists (M0): the historical CVE scorer (benchmark/score_cve_v1.py)
treated "the engine returned no findings for this file" and "the engine did not
analyse this file" identically. Three demonstrated ways that went wrong:

* an invalid config or a missing target makes the engine print
  ``{"results": [], "errors": [...]}`` -- every file in that batch was cached as a
  clean negative;
* a per-rule timeout is reported as a ``warn``-level error while the file still
  appears in ``paths.scanned`` with zero findings -- also cached as clean;
* the cache key hashed (path, size, mtime) of the rule files, so identical bytes
  could miss and changed bytes with a restored mtime could hit.

Here every target gets one of five states, and only states that are a
deterministic function of the key are cached:

    ok           scanned, no target-level diagnostics           cached
    partial      scanned, but some analysis of this target was   cached only if every
                 lost (partial parse, rule timeout)              diagnostic is deterministic
    failed       not analysed: engine crash, invalid output,     never cached
                 process timeout, unparsable target, or the
                 engine silently did not scan it
    unsupported  no rule in the config applies to the target's   cached
                 language (kept in coverage accounting)
    missing      the target file does not exist                  never cached

A consumer must treat only ``ok`` as a complete negative.

Rules the engine cannot load are a property of the (config, engine) pair, not of
a target: they are recorded on every record as ``config_diagnostics`` (kind
``rules-unloadable``) and must be surfaced by the caller -- the historical
``make parity`` check printed "parity OK" while opengrep 1.25.0 dropped 29 rules.
"""
from __future__ import annotations

import datetime as _dt
import json
import os
import shutil
import subprocess
from dataclasses import dataclass, field
from typing import Any, Iterable

import yaml

from .hashing import digest, files_digest, sha256_bytes, sha256_file

# Bump when status classification, record layout, or option handling changes:
# it is part of every cache key, so old records stop being served.
SCANNER_VERSION = "vygl-rules.engine/3"

OK, PARTIAL, FAILED, UNSUPPORTED, MISSING = "ok", "partial", "failed", "unsupported", "missing"
STATES = (OK, PARTIAL, FAILED, UNSUPPORTED, MISSING)
COMPLETE_STATES = (OK,)

EXT_LANG = {
    ".py": "python", ".php": "php", ".js": "javascript", ".jsx": "javascript",
    ".mjs": "javascript", ".cjs": "javascript", ".ts": "typescript", ".tsx": "typescript",
    ".mts": "typescript", ".cts": "typescript", ".java": "java", ".go": "go", ".rb": "ruby",
    ".cs": "csharp", ".c": "c", ".h": "c", ".cpp": "cpp", ".cc": "cpp", ".cxx": "cpp",
    ".hpp": "cpp", ".sol": "solidity", ".kt": "kotlin", ".kts": "kotlin", ".rs": "rust",
    ".scala": "scala", ".swift": "swift",
}

# Engine language aliases -> the directory names used under rules/.
LANG_ALIASES = {
    "js": "javascript", "ts": "typescript", "py": "python", "c#": "csharp", "cs": "csharp",
    "c++": "cpp", "golang": "go", "rb": "ruby", "kt": "kotlin", "sol": "solidity",
    "rs": "rust", "java": "java",
}
ANY_LANGUAGE = {"generic", "regex", "none"}

# Engines apply a `javascript` rule to TypeScript files too, but not a `typescript` rule
# to JavaScript files (observed with opengrep 1.25.0 and semgrep 1.177.0 on directory
# targets). Target selection must follow the engine, or a JavaScript-only rule scanned
# on its own silently skips .ts files it reports on in production.
ALSO_SCANS = {"javascript": {"typescript"}}


def covered_languages(langs) -> set[str]:
    """File languages a set of rule languages is applied to by the engines."""
    out = set(langs)
    for lang in langs:
        out |= ALSO_SCANS.get(lang, set())
    return out


def lang_of(path: str) -> str | None:
    return EXT_LANG.get(os.path.splitext(path)[1].lower())


def _now() -> str:
    return _dt.datetime.now(_dt.timezone.utc).replace(microsecond=0).isoformat()


# --------------------------------------------------------------------- identity

@dataclass(frozen=True)
class EngineIdentity:
    name: str          # "opengrep" | "semgrep" | other executable basename
    path: str          # resolved executable
    version: str       # first line of `<engine> --version`
    sha256: str        # digest of the executable file ("" if unreadable)

    @property
    def is_opengrep(self) -> bool:
        return "opengrep" in self.name

    def as_dict(self) -> dict:
        return {"name": self.name, "path": self.path, "version": self.version,
                "sha256": self.sha256}

    def key(self) -> dict:
        # The path is deliberately not part of the key: the same binary copied
        # elsewhere produces the same results.
        return {"name": self.name, "version": self.version, "sha256": self.sha256}


_ENGINE_CACHE: dict[str, EngineIdentity] = {}


def identify_engine(executable: str) -> EngineIdentity:
    """Resolve and fingerprint an engine executable. Raises FileNotFoundError."""
    resolved = shutil.which(executable) or (executable if os.path.isfile(executable) else None)
    if not resolved:
        raise FileNotFoundError(f"scan engine not found: {executable}")
    resolved = os.path.realpath(resolved)
    if resolved in _ENGINE_CACHE:
        return _ENGINE_CACHE[resolved]
    try:
        out = subprocess.run([resolved, "--version"], capture_output=True, text=True,
                             timeout=120)
        version = (out.stdout or out.stderr).strip().splitlines()[0].strip() if (
            out.stdout or out.stderr) else "unknown"
    except (OSError, subprocess.SubprocessError, IndexError):
        version = "unknown"
    try:
        sha = sha256_file(resolved)
    except OSError:
        sha = ""
    base = os.path.basename(resolved).lower()
    name = "opengrep" if "opengrep" in base else "semgrep" if "semgrep" in base else base
    ident = EngineIdentity(name=name, path=resolved, version=version, sha256=sha)
    _ENGINE_CACHE[resolved] = ident
    return ident


@dataclass(frozen=True)
class ScanOptions:
    """Engine options that can change results. Every field is part of the cache key.

    ``taint_intrafile`` mirrors how the Vygl worker runs opengrep; semgrep OSS
    runs intrafile taint by default and rejects the flag, so it is only passed
    to opengrep (the *declared* mode is recorded either way).
    """
    taint_intrafile: bool = True
    rule_timeout: int = 30
    max_target_bytes: int = 1_000_000
    dataflow_traces: bool = True
    jobs: int = 8                     # not part of the key: must not change results

    def argv(self, engine: EngineIdentity) -> list[str]:
        cmd = ["scan", "--json", "--no-strict", "--x-ignore-semgrepignore-files",
               "--no-git-ignore", "--timeout", str(self.rule_timeout),
               "--max-target-bytes", str(self.max_target_bytes), "--jobs", str(self.jobs)]
        if self.dataflow_traces:
            cmd.append("--dataflow-traces")
        if engine.is_opengrep:
            if self.taint_intrafile:
                cmd.append("--taint-intrafile")
        else:
            cmd += ["--metrics", "off", "--disable-version-check"]
        return cmd

    def key(self) -> dict:
        return {"taint_intrafile": self.taint_intrafile, "rule_timeout": self.rule_timeout,
                "max_target_bytes": self.max_target_bytes,
                "dataflow_traces": self.dataflow_traces}


@dataclass
class ConfigSet:
    """The exact rule configuration passed to the engine, with its content identity."""
    paths: tuple[str, ...]
    sha256: str = ""
    rule_count: int = 0
    languages: frozenset = field(default_factory=frozenset)
    # Rule files whose languages could not be read. Their presence means we cannot
    # claim a target is unsupported: the engine must run and report the problem.
    unreadable: tuple = ()

    @classmethod
    def from_paths(cls, paths: Iterable[str]) -> "ConfigSet":
        ps = tuple(sorted(os.path.abspath(p) for p in paths))
        parts, count, langs, bad = [], 0, set(), []
        for p in ps:
            d, n = files_digest(p)
            parts.append((os.path.basename(p.rstrip(os.sep)) or p, d))
            count += n
            found, unreadable = _config_languages(p)
            langs |= found
            bad += unreadable
        return cls(paths=ps, sha256=digest(parts), rule_count=count,
                   languages=frozenset(langs), unreadable=tuple(sorted(bad)))

    def exists(self) -> bool:
        return bool(self.paths) and all(os.path.exists(p) for p in self.paths)

    def applies_to(self, lang: str | None) -> bool:
        if self.unreadable or self.languages & ANY_LANGUAGE:
            return True
        return lang is not None and lang in covered_languages(self.languages)

    def as_dict(self) -> dict:
        return {"paths": list(self.paths), "sha256": self.sha256,
                "rule_count": self.rule_count, "languages": sorted(self.languages),
                "unreadable": list(self.unreadable)}


def _config_languages(path: str) -> tuple[set[str], list[str]]:
    files = [path] if os.path.isfile(path) else [
        os.path.join(dp, n) for dp, _d, ns in os.walk(path) for n in ns
        if n.endswith((".yaml", ".yml"))]
    langs: set[str] = set()
    bad: list[str] = []
    for f in files:
        try:
            with open(f, encoding="utf-8") as fh:
                doc = yaml.safe_load(fh) or {}
        except (OSError, yaml.YAMLError, UnicodeDecodeError):
            bad.append(f)
            continue
        for r in (doc.get("rules") or []) if isinstance(doc, dict) else []:
            for lang in (r.get("languages") or []) if isinstance(r, dict) else []:
                lang = str(lang).lower()
                langs.add(LANG_ALIASES.get(lang, lang))
    return langs, bad


# ------------------------------------------------------------------------ cache

class ScanCache:
    """Content-addressed store: one JSON record per scan key.

    The key covers the scanner version, engine identity, result-relevant options,
    the config's content digest, and the target's path and content digest.
    Failed or non-deterministic records are never written.
    """

    def __init__(self, root: str | None):
        self.root = root

    def _path(self, key: str) -> str:
        return os.path.join(self.root or "", key[:2], f"{key}.json")

    def get(self, key: str) -> dict | None:
        if not self.root:
            return None
        p = self._path(key)
        try:
            with open(p, encoding="utf-8") as f:
                rec = json.load(f)
        except (OSError, json.JSONDecodeError):
            return None
        # a record whose key does not match is corrupt or foreign: ignore it
        return rec if rec.get("key") == key and rec.get("cacheable") else None

    def put(self, rec: dict) -> None:
        if not self.root or not rec.get("cacheable"):
            return
        p = self._path(rec["key"])
        os.makedirs(os.path.dirname(p), exist_ok=True)
        tmp = p + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(rec, f)
        os.replace(tmp, p)


def scan_key(engine: EngineIdentity, config: ConfigSet, options: ScanOptions,
             target_path: str, target_sha: str) -> str:
    return digest({"scanner": SCANNER_VERSION, "engine": engine.key(),
                   "config": config.sha256, "options": options.key(),
                   "target": {"path": os.path.abspath(target_path), "sha256": target_sha}})


# ------------------------------------------------------------------ classifying

# Error types that mean some analysis of the target was lost but the rest ran.
# Deterministic ones can be cached; resource limits depend on machine load.
_DETERMINISTIC_PARTIAL = {"PartialParsing"}
_RESOURCE = {"Timeout", "OutOfMemory", "Out of memory", "Fixpoint timeout",
             "Too many matches", "StackOverflow", "Stack overflow"}
# Error types that mean the target was not analysed at all.
_FATAL_TARGET = {"Syntax error", "Lexical error", "Parse error", "Other syntax error"}


def _etype(err: dict) -> str:
    t = err.get("type")
    if isinstance(t, list) and t:
        return str(t[0])
    return str(t or "")


def _err_paths(err: dict) -> set[str]:
    out = set()
    if err.get("path"):
        out.add(os.path.abspath(str(err["path"])))
    for sp in err.get("spans") or []:
        if isinstance(sp, dict) and sp.get("file"):
            out.add(os.path.abspath(str(sp["file"])))
    return out


def _record(key: str, target: str, sha: str | None, size: int | None, lang: str | None,
            engine: EngineIdentity, config: ConfigSet, options: ScanOptions, status: str,
            diagnostics: list[dict], findings: list[dict]) -> dict:
    cacheable = status in (OK, UNSUPPORTED) or (
        status == PARTIAL and all(d.get("deterministic") for d in diagnostics))
    return {
        "schema": "vygl.scan-record/1", "scanner": SCANNER_VERSION, "key": key,
        "target": {"path": os.path.abspath(target), "sha256": sha, "bytes": size,
                   "language": lang},
        "engine": engine.as_dict(), "config": config.as_dict(), "options": options.key(),
        "status": status, "diagnostics": diagnostics, "findings": findings,
        "cacheable": cacheable, "scanned_at": _now(),
    }


def _diag(kind: str, message: str, deterministic: bool, **extra: Any) -> dict:
    d = {"kind": kind, "message": message[:2000], "deterministic": deterministic}
    d.update({k: v for k, v in extra.items() if v is not None})
    return d


def _invoke(engine: EngineIdentity, config: ConfigSet, options: ScanOptions,
            targets: list[str], timeout: int) -> tuple[dict | None, dict | None]:
    """Run the engine once. Returns (parsed json, None) or (None, failure diagnostic)."""
    cmd = [engine.path] + options.argv(engine)
    for c in config.paths:
        cmd += ["--config", c]
    cmd += targets
    try:
        pr = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return None, _diag("process-timeout", f"engine exceeded {timeout}s", False)
    except OSError as e:
        return None, _diag("engine-error", f"could not run engine: {e}", False)
    try:
        doc = json.loads(pr.stdout or "")
        if not isinstance(doc, dict) or not isinstance(doc.get("results"), list):
            raise ValueError("no results array")
    except (json.JSONDecodeError, ValueError) as e:
        tail = (pr.stderr or "")[-600:]
        return None, _diag("invalid-output",
                           f"exit {pr.returncode}; unparsable engine output ({e}); "
                           f"stderr: {tail}", False)
    doc["_exit"] = pr.returncode
    return doc, None


def _classify(doc: dict, engine: EngineIdentity, config: ConfigSet, options: ScanOptions,
              chunk: list[tuple[str, str, str, int, str | None]]) -> tuple[dict, dict | None]:
    """Split one engine JSON document into per-target records.

    Returns (records by abs path, invocation-failure diagnostic or None).
    """
    tset = {t for t, *_ in chunk}
    errors = doc.get("errors") or []
    # Rule-level problems (a pattern this engine cannot parse, an invalid rule) are
    # properties of the (config, engine) pair: the engine drops those rules and
    # scans with the rest -- exactly what production does under --no-strict. They
    # are recorded on every record as config diagnostics, reported per run, and fail
    # strict evaluation, but they do not make an individual target's scan partial.
    rule_errs = [e for e in errors if e.get("rule_id") and not (_err_paths(e) & tset)]
    unloadable = sorted({str(e["rule_id"]) for e in rule_errs
                         if str(e.get("level", "")).lower() == "error"})
    # Invocation-level: an error-level diagnostic that names neither a target nor a
    # rule (invalid config file, bad CLI arguments, unusable scanning root) means the
    # scan as a whole is not what we asked for. Nothing it reports is a negative.
    fatal = [e for e in errors if str(e.get("level", "")).lower() == "error"
             and not e.get("rule_id") and not (_err_paths(e) & tset)]
    if fatal:
        msg = "; ".join(str(e.get("message", ""))[:300] for e in fatal[:3])
        return {}, _diag("engine-error", f"exit {doc.get('_exit')}: {msg}", False)

    config_diags = []
    if unloadable:
        config_diags.append(_diag("rules-unloadable",
                                  f"engine could not load {len(unloadable)} rule(s)", True,
                                  rule_ids=unloadable[:500]))
    skipped = sorted({str(r.get("rule_id")) for r in (doc.get("skipped_rules") or [])
                      if isinstance(r, dict) and r.get("rule_id")})
    if skipped:
        config_diags.append(_diag("rules-skipped", f"engine skipped {len(skipped)} rule(s)",
                                  True, rule_ids=skipped[:500]))
    for e in errors:
        if (_err_paths(e) & tset) or e in rule_errs:
            continue
        if str(e.get("level", "")).lower() != "error":
            config_diags.append(_diag("config-warning", str(e.get("message", "")), True,
                                      type=_etype(e), rule_id=e.get("rule_id")))

    scanned = {os.path.abspath(p) for p in ((doc.get("paths") or {}).get("scanned") or [])}
    by_path: dict[str, list] = {t: [] for t in tset}
    for r in doc.get("results") or []:
        rp = os.path.abspath(str(r.get("path", "")))
        if rp in by_path:
            by_path[rp].append(r)
    errs_by_path: dict[str, list] = {t: [] for t in tset}
    for e in errors:
        for p in _err_paths(e) & tset:
            errs_by_path[p].append(e)

    out = {}
    for t, key, sha, size, lang in chunk:
        diags = []
        status = OK
        for e in errs_by_path[t]:
            et = _etype(e)
            if et in _FATAL_TARGET:
                diags.append(_diag("parse-failed", str(e.get("message", "")), True, type=et))
                status = FAILED
            elif et in _DETERMINISTIC_PARTIAL:
                diags.append(_diag("parse-partial", str(e.get("message", "")), True, type=et))
            elif et in _RESOURCE:
                diags.append(_diag("resource-limit", str(e.get("message", "")), False,
                                   type=et, rule_id=e.get("rule_id")))
            else:
                diags.append(_diag("engine-error", str(e.get("message", "")), False,
                                   type=et, rule_id=e.get("rule_id")))
        if t not in scanned:
            if errs_by_path[t]:
                status = FAILED
            elif not config.applies_to(lang):
                status = UNSUPPORTED
                diags.append(_diag("no-rules", f"no rule in the config targets {lang}", True))
            else:
                # Rules exist for the language but the engine did not scan the file
                # and said nothing: an ignore file, size limit or path filter. Never
                # a negative.
                status = FAILED
                diags.append(_diag("not-scanned",
                                   "engine did not scan this target and reported no error "
                                   "(ignore rules, size limit, or path filter)", False))
        elif status != FAILED and diags:
            status = PARTIAL
        findings = by_path[t] if status in (OK, PARTIAL) else []
        rec = _record(key, t, sha, size, lang, engine, config, options, status, diags,
                      findings)
        rec["config_diagnostics"] = config_diags
        out[t] = rec
    return out, None


# ----------------------------------------------------------------------- public

def scan(engine: EngineIdentity, config: ConfigSet, targets: Iterable[str],
         options: ScanOptions | None = None, cache: ScanCache | None = None,
         timeout: int = 1800, chunk_size: int = 100,
         progress=None) -> dict[str, dict]:
    """Scan ``targets`` with ``config``; return a record per absolute target path."""
    options = options or ScanOptions()
    cache = cache or ScanCache(None)
    results: dict[str, dict] = {}
    todo: list[tuple[str, str, str, int, str | None]] = []
    for t in dict.fromkeys(os.path.abspath(x) for x in targets):
        lang = lang_of(t)
        if not os.path.isfile(t):
            key = digest({"missing": t, "config": config.sha256})
            results[t] = _record(key, t, None, None, lang, engine, config, options, MISSING,
                                 [_diag("missing-target", "target file does not exist",
                                        False)], [])
            continue
        with open(t, "rb") as f:
            data = f.read()
        sha, size = sha256_bytes(data), len(data)
        key = scan_key(engine, config, options, t, sha)
        hit = cache.get(key)
        if hit is not None:
            hit["cache_hit"] = True
            results[t] = hit
            continue
        if not config.applies_to(lang):
            rec = _record(key, t, sha, size, lang, engine, config, options, UNSUPPORTED,
                          [_diag("no-rules", f"no rule in the config targets {lang}", True)],
                          [])
            cache.put(rec)
            results[t] = rec
            continue
        todo.append((t, key, sha, size, lang))

    if todo and not config.exists():
        for t, key, sha, size, lang in todo:
            results[t] = _record(key, t, sha, size, lang, engine, config, options, FAILED,
                                 [_diag("engine-error", "rule config path does not exist",
                                        False)], [])
        return results

    def run_chunk(chunk, allow_split: bool) -> None:
        doc, fail = _invoke(engine, config, options, [c[0] for c in chunk], timeout)
        recs = None
        if doc is not None:
            recs, fail = _classify(doc, engine, config, options, chunk)
        if fail is not None:
            # One bad target can void a whole invocation: bisect so the failure is
            # pinned to the target(s) that caused it (2*log2(n) extra runs for one bad
            # target instead of n). Process timeouts are not bisected: each half
            # could time out again at full cost; per-rule timeouts and the engine's
            # timeout threshold are what keep one pathological file from stalling.
            if allow_split and len(chunk) > 1 and fail["kind"] != "process-timeout":
                mid = len(chunk) // 2
                run_chunk(chunk[:mid], True)
                run_chunk(chunk[mid:], True)
                return
            for t, key, sha, size, lang in chunk:
                results[t] = _record(key, t, sha, size, lang, engine, config, options,
                                     FAILED, [fail], [])
            return
        for t, rec in recs.items():
            cache.put(rec)
            results[t] = rec

    for i in range(0, len(todo), chunk_size):
        chunk = todo[i:i + chunk_size]
        if progress:
            progress(f"scan {engine.name}: {i + len(chunk)}/{len(todo)} targets")
        run_chunk(chunk, True)
    return results


def status_counts(records: Iterable[dict]) -> dict[str, int]:
    counts = {s: 0 for s in STATES}
    for r in records:
        counts[r["status"]] = counts.get(r["status"], 0) + 1
    return counts
