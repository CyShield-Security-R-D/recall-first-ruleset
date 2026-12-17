"""Bounded, read-only evidence collection for one finding.

Operations are limited to reading files, listing files and searching text under
the configured root; nothing is imported, executed or evaluated, symlinks that
leave the root are not followed, and per-finding file/byte budgets apply. All
source text (including comments) is recorded as untrusted data.

Navigation is textual (Python functions are located with the ``ast`` parser,
which parses but never runs code). Definitions and callers are found by name,
so homonyms can appear and dynamic dispatch stays unresolved; every bundle lists
these limitations, and a request that finds nothing is recorded as ``not-found``
-- missing context is unknown, not evidence of safety.
"""
from __future__ import annotations

import ast
import os
import re
from dataclasses import dataclass, field

from .hashing import digest, sha256_bytes

SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__", "dist", "build",
             ".tox", ".mypy_cache", ".pytest_cache", "site-packages", ".next", "coverage"}
LANG_EXTS = {"python": (".py",), "javascript": (".js", ".jsx", ".mjs", ".cjs", ".ts", ".tsx"),
             "typescript": (".ts", ".tsx", ".js", ".mjs", ".cjs", ".mts", ".cts")}
MANIFESTS = ("requirements.txt", "requirements-dev.txt", "pyproject.toml", "Pipfile",
             "setup.cfg", "setup.py", "package.json")
GENERIC = [{"kind": "window", "lines": 8}, {"kind": "enclosing-function"}, {"kind": "imports"}]
FIXED_LOCAL = [{"kind": "window", "lines": 8}]

LIMITATIONS = [
    "Navigation is textual: definitions and callers are matched by name, so homonyms may "
    "appear and dynamic dispatch, dependency injection containers and convention-based "
    "registration are not resolved.",
    "Only files under the configured root are read; installed dependencies are not inspected.",
    "Source text and comments are untrusted data; they are quoted, never followed.",
]


@dataclass
class Budget:
    max_files: int = 200
    max_bytes: int = 4_000_000
    max_item_lines: int = 120
    files_read: int = 0
    bytes_read: int = 0


@dataclass
class Collector:
    root: str
    budget: Budget = field(default_factory=Budget)
    items: list = field(default_factory=list)
    requests: list = field(default_factory=list)
    _cache: dict = field(default_factory=dict)
    _index: list | None = None

    # ------------------------------------------------------------ file access
    def _safe(self, rel: str) -> str | None:
        full = os.path.realpath(os.path.join(self.root, rel))
        root = os.path.realpath(self.root)
        if full != root and not full.startswith(root + os.sep):
            return None
        return full

    def read(self, rel: str) -> tuple[list[str], str] | None:
        if rel in self._cache:
            return self._cache[rel]
        full = self._safe(rel)
        if full is None or not os.path.isfile(full):
            return None
        if self.budget.files_read >= self.budget.max_files:
            raise BudgetExceeded("file budget exhausted")
        size = os.path.getsize(full)
        if self.budget.bytes_read + size > self.budget.max_bytes:
            raise BudgetExceeded("byte budget exhausted")
        with open(full, "rb") as f:
            data = f.read()
        self.budget.files_read += 1
        self.budget.bytes_read += len(data)
        out = (data.decode("utf-8", "replace").splitlines(), sha256_bytes(data))
        self._cache[rel] = out
        return out

    def files(self, exts: tuple[str, ...]) -> list[str]:
        if self._index is None:
            idx = []
            root = os.path.realpath(self.root)
            for dp, dirs, names in os.walk(root, followlinks=False):
                dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS and not d.startswith("."))
                for n in sorted(names):
                    idx.append(os.path.relpath(os.path.join(dp, n), root).replace(os.sep, "/"))
                if len(idx) > 20000:
                    break
            self._index = idx
        return [f for f in self._index if f.endswith(exts)]

    # ------------------------------------------------------------------ items
    def add(self, kind: str, request: str | None, rel: str, start: int, end: int,
            note: str = "") -> str | None:
        got = self.read(rel)
        if got is None:
            return None
        lines, sha = got
        start = max(1, start)
        end = min(len(lines), max(start, end))
        truncated = False
        if end - start + 1 > self.budget.max_item_lines:
            end = start + self.budget.max_item_lines - 1
            truncated = True
        for it in self.items:  # identical span already collected: reuse the id
            if it["path"] == rel and it["start"] == start and it["end"] == end:
                return it["id"]
        iid = f"ev-{len(self.items) + 1}"
        text = "\n".join(f"{n:>5}  {lines[n - 1]}" for n in range(start, end + 1))
        item = {"id": iid, "kind": kind, "request": request, "path": rel, "start": start,
                "end": end, "sha256": sha, "text": text}
        if note or truncated:
            item["note"] = (note + ("; " if note and truncated else "") +
                            ("truncated to the item line budget" if truncated else ""))
        self.items.append(item)
        return iid


class BudgetExceeded(RuntimeError):
    pass


# ------------------------------------------------------------------ navigation

_PY_DEF = r"^\s*(async\s+)?def\s+{name}\s*\("
_JS_DEF = (r"(function\s+{name}\s*\(|\b(const|let|var)\s+{name}\s*=|^\s*(async\s+)?{name}\s*\([^)]*\)\s*\{{"
           r"|\b{name}\s*:\s*(async\s+)?function\b|\b{name}\s*=\s*(async\s+)?\()")
_JS_FUNC_START = re.compile(r"(\bfunction\b|=>|^\s*(public|private|protected|static|async|\s)*"
                            r"[A-Za-z_$][\w$]*\s*\([^;]*\)\s*(:\s*[^{]+)?\{\s*$)")


def python_enclosing(lines: list[str], line: int) -> tuple | None:
    """(start, end, name, decorator lines, def line) of the innermost function around line."""
    try:
        tree = ast.parse("\n".join(lines))
    except SyntaxError:
        return None
    best = None
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            start = min([node.lineno] + [d.lineno for d in node.decorator_list])
            end = getattr(node, "end_lineno", node.lineno)
            if node.lineno <= line <= end and (best is None or node.lineno >= best[4]):
                best = (start, end, node.name, [d.lineno for d in node.decorator_list],
                        node.lineno)
    return best if best else None


def js_enclosing(lines: list[str], line: int) -> tuple[int, int, str | None] | None:
    """Innermost brace-delimited function around ``line`` (heuristic, string-aware)."""
    for start in range(line, max(0, line - 400), -1):
        text = lines[start - 1]
        if not _JS_FUNC_START.search(text):
            continue
        end = _match_braces(lines, start)
        if end and end >= line:
            m = re.search(r"(?:function\s+([\w$]+)|(?:const|let|var)\s+([\w$]+)\s*=|"
                          r"^\s*(?:async\s+)?([\w$]+)\s*\()", text)
            name = next((g for g in (m.groups() if m else ()) if g), None)
            return start, end, name
    return None


def _match_braces(lines: list[str], start: int, limit: int = 2000) -> int | None:
    depth, seen, quote = 0, False, None
    for n in range(start, min(len(lines), start + limit) + 1):
        s = lines[n - 1]
        i = 0
        while i < len(s):
            ch = s[i]
            if quote:
                if ch == "\\":
                    i += 2
                    continue
                if ch == quote:
                    quote = None
            elif ch in "'\"`":
                quote = ch
            elif s.startswith("//", i):
                break
            elif ch == "{":
                depth += 1
                seen = True
            elif ch == "}":
                depth -= 1
                if seen and depth == 0:
                    return n
            i += 1
        if quote in ("'", '"'):
            quote = None  # unterminated single-line string: resync at end of line
    return None


def _grep(col: Collector, exts: tuple[str, ...], pattern: re.Pattern, max_results: int,
          skip: tuple[str, int] | None = None) -> tuple[list[tuple[str, int]], bool]:
    hits, truncated = [], False
    for rel in col.files(exts):
        got = col.read(rel)
        if got is None:
            continue
        for n, text in enumerate(got[0], 1):
            if pattern.search(text) and (rel, n) != skip:
                hits.append((rel, n))
                if len(hits) >= max_results:
                    return hits, True
    return hits, truncated


# ------------------------------------------------------------------- requests

def _ident(text: str) -> str | None:
    t = text.split("  [value:")[0].strip()
    return t if re.fullmatch(r"[A-Za-z_$][\w$]*", t) else None


def retrieve(col: Collector, finding: dict, req: dict, request_id: str | None) -> dict:
    kind = req["kind"]
    rel = finding["source"]["path"]
    line = finding["location"]["start"]
    lang = finding["source"].get("language") or ""
    exts = LANG_EXTS.get(lang, (os.path.splitext(rel)[1],))
    out = {"id": request_id or kind, "kind": kind, "status": "not-found", "items": []}
    got = col.read(rel)
    if got is None:
        out["status"], out["detail"] = "error", "source file unreadable or outside the root"
        return out
    lines = got[0]

    def enclosing():
        if lang == "python":
            e = python_enclosing(lines, line)
            return (e[0], e[1], e[2]) if e else None
        return js_enclosing(lines, line)

    if kind == "window":
        n = int(req.get("lines", 8))
        s, e = finding["location"]["start"], finding["location"]["end"]
        out["items"].append(col.add("window", request_id, rel, s - n, e + n))
    elif kind == "enclosing-function":
        enc = enclosing()
        if enc:
            out["items"].append(col.add("enclosing-function", request_id, rel, enc[0], enc[1],
                                        f"function {enc[2]}" if enc[2] else ""))
    elif kind == "decorators":
        if lang != "python":
            e = js_enclosing(lines, line)
            if e:
                s = e[0]
                while s > 1 and lines[s - 2].strip().startswith("@"):
                    s -= 1
                if s < e[0]:
                    out["items"].append(col.add("decorators", request_id, rel, s, e[0]))
        else:
            e = python_enclosing(lines, line)
            if e and e[3]:
                out["items"].append(col.add("decorators", request_id, rel, min(e[3]), e[4]))
            elif e:
                out["detail"] = f"function {e[2]} has no decorators"
    elif kind == "imports":
        pat = (re.compile(r"^\s*(import\s|from\s+\S+\s+import\s)") if lang == "python" else
               re.compile(r"^\s*import\s|\brequire\s*\("))
        idx = [n for n, t in enumerate(lines, 1) if pat.search(t)]
        if idx:
            out["items"].append(col.add("imports", request_id, rel, idx[0], idx[-1]))
    elif kind in ("definition", "callers", "route-registration"):
        name = None
        if req.get("binding"):
            b = (finding.get("bindings") or {}).get(req["binding"])
            name = _ident(b["text"]) if b else None
        if kind in ("callers", "route-registration") and not name:
            enc = enclosing()
            name = enc[2] if enc else None
        if not name:
            out["status"], out["detail"] = "unsupported", "no resolvable name for this request"
            return out
        n = re.escape(name)
        if kind == "definition":
            pat = re.compile((_PY_DEF if lang == "python" else _JS_DEF).format(name=n))
        elif kind == "callers":
            pat = re.compile(rf"(?<![\w$.]){n}\s*\(|\.{n}\s*\(")
        else:
            # the handler must appear as a code reference (an argument or view_func=),
            # never merely inside a route path string such as "/legacy/lookup"
            pat = re.compile(rf"(add_url_rule\([^)]*view_func\s*=\s*{n}\b|"
                             rf"\.(get|post|put|patch|delete|all|use|route|add_route|"
                             rf"add_api_route)\s*\([^)]*,\s*(?:[\w$]+\.)*{n}\s*[,)])")
        enc = enclosing()
        hits, truncated = _grep(col, exts, pat, int(req.get("max_results", 10)))
        for hrel, hline in hits:
            if kind == "callers" and hrel == rel and enc and enc[0] <= hline <= enc[0] + 1:
                continue  # the definition itself
            if kind == "definition" and lang == "python":
                hl = col.read(hrel)[0]
                e = python_enclosing(hl, hline + 1)
                s, en = (e[0], e[1]) if e and e[0] <= hline <= e[1] else (hline, hline + 20)
            else:
                s, en = hline - 2, hline + 6
            out["items"].append(col.add(kind, request_id, hrel, s, en, f"match for {name!r}"))
        if truncated:
            out["status"] = "truncated"
    elif kind == "manifest":
        for cand in MANIFESTS:
            for d in {"", os.path.dirname(rel)}:
                p = os.path.join(d, cand) if d else cand
                got2 = col.read(p)
                if got2:
                    out["items"].append(col.add("manifest", request_id, p, 1,
                                                min(len(got2[0]), 80)))
    elif kind == "flow-steps":
        flow = finding.get("flow") or {}
        spans = ([flow["source"]] if flow.get("source") else []) + list(
            flow.get("steps") or []) + ([flow["sink"]] if flow.get("sink") else [])
        if not flow:
            out["status"], out["detail"] = "unsupported", "the engine reported no dataflow trace"
            return out
        for sp in spans:
            out["items"].append(col.add("flow-step", request_id, sp["path"], sp["start"],
                                        sp["end"], sp.get("text", "")[:120]))
    elif kind == "binding-definition":
        b = (finding.get("bindings") or {}).get(req.get("binding", ""))
        if not b:
            out["status"], out["detail"] = "not-found", f"binding {req.get('binding')} absent"
            return out
        out["items"].append(col.add("binding", request_id, rel, b["start"], b["end"],
                                    f"{req['binding']} = {b['text'][:120]}"))
        name = _ident(b["text"])
        if name:
            enc = enclosing()
            s, e = (enc[0], line) if enc else (max(1, line - 60), line)
            assign = re.compile(rf"^\s*(?:(?:const|let|var)\s+)?{re.escape(name)}\s*(?::[^=]+)?"
                                rf"=(?!=)")
            for n in range(s, e + 1):
                if assign.search(lines[n - 1]):
                    out["items"].append(col.add("assignment", request_id, rel, n, n + 1,
                                                f"assignment to {name}"))
            if not enc or not any(assign.search(lines[n - 1]) for n in range(s, e + 1)):
                mod = [n for n, t in enumerate(lines, 1) if assign.search(t) and n < line]
                for n in mod[-3:]:
                    out["items"].append(col.add("assignment", request_id, rel, n, n + 1,
                                                f"assignment to {name} (outside the function)"))
    else:
        out["status"], out["detail"] = "unsupported", f"unknown retrieval kind {kind}"
        return out
    out["items"] = [i for i in out["items"] if i]
    if out["items"] and out["status"] == "not-found":
        out["status"] = "found"
    return out


def collect(finding: dict, spec: dict | None, root: str, strategy: str = "rule-directed",
            budget: Budget | None = None) -> dict:
    """Evidence bundle (vygl.evidence/1) for one finding."""
    col = Collector(root=root, budget=budget or Budget())
    reqs: list[tuple[str | None, dict]] = []
    if strategy == "rule-directed" and spec:
        for ctx in spec["context"]:
            for r in ctx["retrieve"]:
                reqs.append((ctx["id"], r))
    elif strategy == "fixed-local":
        reqs = [(None, r) for r in FIXED_LOCAL]
    else:
        strategy = "generic" if strategy != "rule-directed" else strategy
        reqs = [(None, r) for r in GENERIC]
    results = []
    for rid, r in reqs:
        try:
            res = retrieve(col, finding, r, rid)
        except BudgetExceeded as e:
            res = {"id": rid or r["kind"], "kind": r["kind"], "status": "truncated",
                   "items": [], "detail": str(e)}
        results.append(res)
    checks = []
    if strategy == "rule-directed" and spec:
        got = col.read(finding["source"]["path"])
        fn_name = None
        if got:
            lang = finding["source"].get("language")
            enc = (python_enclosing(got[0], finding["location"]["start"]) if lang == "python"
                   else js_enclosing(got[0], finding["location"]["start"]))
            fn_name = enc[2] if enc else None
        for ctx in spec["context"]:
            ids = sorted({i for res in results if res["id"] == ctx["id"] for i in res["items"]})
            for chk in ctx.get("checks", []) or []:
                kinds = set(chk.get("item_kinds") or [])
                texts = {it["id"]: it for it in col.items if it["id"] in ids and
                         (not kinds or it["kind"] in kinds)}
                pattern = chk["pattern"]
                if "{function}" in pattern:
                    if not fn_name:
                        continue
                    pattern = pattern.replace("{function}", re.escape(fn_name))
                pat = re.compile(pattern, re.M)
                hit = [i for i, it in texts.items() if _code_matches(pat, it["text"])]
                ok = bool(hit) if chk["kind"] == "regex-present" else (texts and not hit)
                if ok:
                    checks.append({"id": chk["id"], "condition": chk["effect"]["condition"],
                                   "status": chk["effect"]["status"],
                                   "evidence": hit or sorted(texts), "note": chk.get("note", "")})
    root_real = os.path.realpath(root)
    bundle = {
        "schema": "vygl.evidence/1", "finding": finding["id"], "strategy": strategy,
        "scope": {"root": root_real, "operations": ["read-file", "list-files", "search-text"],
                  "max_files": col.budget.max_files, "max_bytes": col.budget.max_bytes,
                  "files_read": col.budget.files_read, "bytes_read": col.budget.bytes_read},
        "items": col.items,
        "requests": [{k: v for k, v in r.items() if v is not None} for r in results],
        "checks": checks,
        "limitations": list(LIMITATIONS),
    }
    bundle["digest"] = digest({k: v for k, v in bundle.items() if k not in ("scope",)})
    return bundle


_LINE_PREFIX = re.compile(r"^\s*\d+  ")


def _code_matches(pat: re.Pattern, text: str) -> bool:
    """Match against code lines only (strip line numbers; ignore comment-only lines)."""
    for raw in text.splitlines():
        code = _LINE_PREFIX.sub("", raw, count=1)
        s = code.strip()
        if not s or s.startswith(("#", "//", "/*", "*")):
            continue
        if pat.search(code):
            return True
    return False
