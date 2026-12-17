"""Discover which rules apply to a repository, with the reason for each decision.

Bounded and read-only: files are listed and read (never imported or executed),
directories such as node_modules/.git/venvs are skipped, and per-run file/byte
limits apply. Detection uses the spec's applicability data: languages by file
extension, frameworks by import lines and dependency manifests. A rule without a
spec (catalog rules outside the pack) is matched on language only and says so.
"""
from __future__ import annotations

import json
import os
import re

from .engine import EXT_LANG, covered_languages
from .evidence import SKIP_DIRS
from .knowledge import KnowledgeBase

MAX_FILES, MAX_BYTES = 5000, 50_000_000


def _walk(root: str):
    n = 0
    for dp, dirs, names in os.walk(root, followlinks=False):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS and not d.startswith("."))
        for name in sorted(names):
            n += 1
            if n > MAX_FILES:
                return
            yield os.path.relpath(os.path.join(dp, name), root).replace(os.sep, "/")


def _manifest_packages(root: str, rel: str) -> dict[str, set[str]]:
    full = os.path.join(root, rel)
    base = os.path.basename(rel)
    out: dict[str, set[str]] = {}
    try:
        text = open(full, encoding="utf-8", errors="replace").read(500_000)
    except OSError:
        return out
    if base == "package.json":
        try:
            doc = json.loads(text)
        except json.JSONDecodeError:
            return out
        pk = set()
        for k in ("dependencies", "devDependencies", "peerDependencies"):
            pk |= set((doc.get(k) or {}).keys())
        out["npm"] = pk
    elif base.startswith("requirements") and base.endswith(".txt") or base in (
            "Pipfile", "pyproject.toml", "setup.cfg", "setup.py"):
        names = set(m.group(1) for m in re.finditer(
            r"^\s*[\"']?([A-Za-z0-9_.\-]+)\s*(?:\[[^\]]*\])?\s*(?:[<>=!~;\"',]|$)", text, re.M))
        out["pip"] = {n.lower() for n in names}
    return out


def scan_repository(root: str) -> dict:
    langs: dict[str, int] = {}
    files_by_lang: dict[str, list[str]] = {}
    manifests: dict[str, set[str]] = {}
    manifest_files = []
    for rel in _walk(root):
        lang = EXT_LANG.get(os.path.splitext(rel)[1].lower())
        if lang:
            langs[lang] = langs.get(lang, 0) + 1
            files_by_lang.setdefault(lang, []).append(rel)
        base = os.path.basename(rel)
        if base == "package.json" or base in ("Pipfile", "pyproject.toml", "setup.cfg",
                                              "setup.py") or (base.startswith("requirements")
                                                              and base.endswith(".txt")):
            manifest_files.append(rel)
            for k, v in _manifest_packages(root, rel).items():
                manifests.setdefault(k, set()).update(v)
    return {"languages": langs, "files": files_by_lang, "manifests": manifests,
            "manifest_files": manifest_files}


def _import_hits(root: str, files: list[str], patterns: list[str], budget: list[int],
                 limit: int = 3) -> list[str]:
    regs = [re.compile(p, re.M) for p in patterns]
    hits = []
    for rel in files:
        if budget[0] <= 0:
            break
        try:
            text = open(os.path.join(root, rel), encoding="utf-8", errors="replace").read(200_000)
        except OSError:
            continue
        budget[0] -= len(text)
        for r in regs:
            m = r.search(text)
            if m:
                line = text[:m.start()].count("\n") + 1
                hits.append(f"{rel}:{line}")
                break
        if len(hits) >= limit:
            break
    return hits


def discover(root: str, kb: KnowledgeBase, rule_ids: list[str],
             statuses: dict[str, str] | None = None) -> dict:
    repo = scan_repository(root)
    budget = [MAX_BYTES]
    results = []
    for rid in rule_ids:
        spec = kb.spec_for_rule(rid)
        entry = {"rule": rid, "status": (statuses or {}).get(rid), "applies": False,
                 "reasons": [], "spec": spec.path if spec else None}
        if spec is None:
            entry["reasons"].append("no specification: language-only matching")
            results.append(entry)
            continue
        app = spec.doc["applicability"]
        # the engines also apply javascript rules to TypeScript files
        langs = [lang for lang in sorted(covered_languages(app["languages"]))
                 if repo["languages"].get(lang)]
        if not langs:
            entry["reasons"].append(f"no {'/'.join(app['languages'])} files")
            results.append(entry)
            continue
        entry["reasons"].append("; ".join(f"{repo['languages'][lang]} {lang} file(s)"
                                          for lang in langs))
        files = [f for lang in langs for f in repo["files"][lang]]
        primary_found = None
        primaries = [fw for fw in app.get("frameworks", []) if fw.get("role", "primary") ==
                     "primary"]
        for fw in app.get("frameworks", []):
            det = fw.get("detect") or {}
            ev = []
            for kind, pkgs in (det.get("manifests") or {}).items():
                have = repo["manifests"].get(kind, set())
                found = sorted({p.lower() for p in pkgs if p.lower() in have})
                if found:
                    ev.append(f"{kind} manifest declares {', '.join(found)}")
            hits = _import_hits(root, files, det.get("imports") or [], budget)
            if hits:
                ev.append("imported at " + ", ".join(hits))
            if ev:
                entry["reasons"].append(f"{fw['name']}: " + "; ".join(ev))
                if fw.get("role", "primary") == "primary":
                    primary_found = fw["name"]
            elif fw.get("role", "primary") == "primary":
                entry["reasons"].append(f"{fw['name']}: not detected")
        entry["applies"] = bool(primary_found) or not primaries
        results.append(entry)
    return {"schema": "vygl.discovery/1", "root": os.path.realpath(root),
            "languages": repo["languages"], "manifests": repo["manifest_files"],
            "rules": results,
            "limitations": ["Framework detection reads import lines and manifests only; "
                            "vendored or dynamically imported frameworks can be missed.",
                            f"At most {MAX_FILES} files are listed."]}
