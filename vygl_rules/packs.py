"""Rule packs: explicit selections of catalog rules with their own identity.

A pack is ``packs/<id>/pack.yaml`` (contract vygl.pack/1). Its identity is a
content digest over everything that can change what the pack means:

    the manifest, each selected rule YAML, each rule's spec, the class knowledge
    records those specs use, their repair examples and semantic tests, and the
    contract schemas.

``pack.lock.json`` records that digest deterministically (no timestamps), so CI
can fail when any of those files changes without the lock being regenerated --
the same discipline manifest.json applies to the whole catalog. The catalog's
manifest.json contract is untouched: the pack identity is separate.

A rule may carry status ``reviewed`` only if ``pack check`` finds an accepted
review record in its spec and a passing validation record (``validation.json``,
written by ``pack test``) for the current pack digest.
"""
from __future__ import annotations

import json
import os
from dataclasses import dataclass, field

import yaml

from . import contracts
from .hashing import sha256_file, tree_digest
from .knowledge import Issue, KnowledgeBase

LOCK_SCHEMA = "vygl.pack-lock/1"
VALIDATION_SCHEMA = "vygl.pack-validation/1"


@dataclass
class Pack:
    root: str
    id: str
    dir: str
    doc: dict
    kb: KnowledgeBase
    load_issues: list = field(default_factory=list)

    @classmethod
    def load(cls, root: str, pack_id: str, kb: KnowledgeBase | None = None) -> "Pack":
        d = os.path.join(root, "packs", pack_id)
        path = os.path.join(d, "pack.yaml")
        if not os.path.isfile(path):
            raise FileNotFoundError(f"no pack manifest at {os.path.relpath(path, root)}")
        with open(path, encoding="utf-8") as f:
            doc = yaml.safe_load(f) or {}
        p = cls(root=root, id=pack_id, dir=d, doc=doc, kb=kb or KnowledgeBase.load(root))
        for e in contracts.errors(doc, "vygl.pack/1"):
            p.load_issues.append(Issue("error", os.path.relpath(path, root), e))
        return p

    @property
    def version(self) -> str:
        return self.doc.get("version", "0.0.0")

    def entries(self) -> list[dict]:
        return list(self.doc.get("rules") or [])

    def rule_ids(self) -> list[str]:
        return [r["id"] for r in self.entries()]

    def status_of(self, rule_id: str) -> str | None:
        for r in self.entries():
            if r["id"] == rule_id:
                return r["status"]
        return None

    def rule_paths(self) -> list[str]:
        """Repo-relative rule YAML paths for the selected rules (via their specs)."""
        out = []
        for rid in self.rule_ids():
            spec = self.kb.spec_for_rule(rid)
            if spec:
                out.append(spec.doc["rule"])
        return out

    # ---------------------------------------------------------------- identity
    def identity_files(self) -> list[str]:
        files = {os.path.relpath(os.path.join(self.dir, "pack.yaml"), self.root)}
        classes = set()
        for rid in self.rule_ids():
            spec = self.kb.spec_for_rule(rid)
            if spec is None:
                continue
            files.add(spec.path)
            files.add(spec.doc["rule"])
            classes.add(spec.cls)
            tests = spec.doc.get("tests") or {}
            for f in [tests.get("fixture")] + list(tests.get("semantic") or []) + list(
                    tests.get("probes") or []):
                if f:
                    files.add(f)
            for ex in (spec.doc.get("repair") or {}).get("examples", []):
                exdir = os.path.join(self.root, ex["dir"])
                for dp, dirs, names in os.walk(exdir):
                    dirs[:] = sorted(x for x in dirs if x != "__pycache__")
                    for n in names:
                        if not n.endswith(".pyc"):
                            files.add(os.path.relpath(os.path.join(dp, n), self.root))
        for c in classes:
            if c in self.kb.class_paths:
                files.add(self.kb.class_paths[c])
        return sorted(f.replace(os.sep, "/") for f in files)

    def file_digests(self) -> dict[str, str]:
        out = {}
        for rel in self.identity_files():
            full = os.path.join(self.root, rel)
            out[rel] = sha256_file(full) if os.path.isfile(full) else "missing"
        # Contract schemas are keyed by name, not location, so a pack has the same
        # identity from a checkout and from an installed package.
        for f in contracts.contract_files():
            out["contracts/" + os.path.basename(f)] = sha256_file(f)
        return out

    def digest(self) -> str:
        return tree_digest(self.file_digests().items())

    def identity(self) -> dict:
        dg = self.digest()
        return {"id": self.id, "version": self.version, "digest": dg,
                "ref": f"{self.id}@{self.version}+{dg[:12]}"}

    def render_lock(self) -> str:
        ident = self.identity()
        rules = []
        for e in self.entries():
            spec = self.kb.spec_for_rule(e["id"])
            rules.append({"id": e["id"], "status": e["status"], "cell": e["cell"],
                          "rule": spec.doc["rule"] if spec else None,
                          "spec": spec.path if spec else None,
                          "spec_revision": spec.doc.get("revision") if spec else None})
        lock = {"schema": LOCK_SCHEMA, "pack": ident["id"], "version": ident["version"],
                "digest": ident["digest"], "ref": ident["ref"], "rules": rules,
                "files": self.file_digests()}
        return json.dumps(lock, indent=1, sort_keys=True) + "\n"

    def lock_path(self) -> str:
        return os.path.join(self.dir, "pack.lock.json")

    def validation_path(self) -> str:
        return os.path.join(self.dir, "validation.json")

    def read_validation(self) -> dict | None:
        try:
            with open(self.validation_path(), encoding="utf-8") as f:
                return json.load(f)
        except (OSError, json.JSONDecodeError):
            return None

    # ------------------------------------------------------------------- check
    def check(self, require_validation: bool = True) -> list[Issue]:
        """Everything that must hold before the pack's labels can be trusted."""
        issues = list(self.load_issues)
        where = os.path.relpath(os.path.join(self.dir, "pack.yaml"), self.root)
        kb_issues = self.kb.validate()
        mine = {self.kb.spec_for_rule(r).path for r in self.rule_ids()
                if self.kb.spec_for_rule(r)}
        issues += [i for i in kb_issues if i.where in mine or i.where.startswith(
            "knowledge/classes")]
        cells = {c["id"] for c in (self.doc.get("scope") or {}).get("cells", [])}
        cand = {c["id"]: c for c in self.doc.get("candidates", [])}
        for e in self.entries():
            rid = e["id"]
            if e["cell"] not in cells:
                issues.append(Issue("error", where, f"{rid}: unknown cell {e['cell']}"))
            spec = self.kb.spec_for_rule(rid)
            if spec is None:
                issues.append(Issue("error", where, f"{rid}: no spec"))
                continue
            if cand.get(rid, {}).get("disposition") != "included":
                issues.append(Issue("error", where, f"{rid}: selected but its candidate "
                                    "disposition is not 'included'"))
            if e["status"] == "reviewed":
                reviews = spec.doc.get("review") or []
                if not any(r["outcome"] in ("accepted", "accepted-with-limitations")
                           for r in reviews):
                    issues.append(Issue("error", where, f"{rid}: 'reviewed' without an "
                                        "accepted review record"))
        for cid, c in cand.items():
            if c["disposition"] == "included" and cid not in self.rule_ids():
                issues.append(Issue("error", where, f"candidate {cid} included but not "
                                    "selected"))
            if c["cell"] not in cells:
                issues.append(Issue("error", where, f"candidate {cid}: unknown cell"))
            path = os.path.join(self.root, "rules", *cid.split(".")[1:-1],
                                cid.split(".")[-1] + ".yaml")
            if not os.path.isfile(path):
                issues.append(Issue("error", where, f"candidate {cid}: no rule file at "
                                    f"{os.path.relpath(path, self.root)}"))
        # lock freshness
        try:
            with open(self.lock_path(), encoding="utf-8") as f:
                current = f.read()
        except OSError:
            current = None
        if current != self.render_lock():
            issues.append(Issue("error", os.path.relpath(self.lock_path(), self.root),
                                "stale or missing; run `vygl-rules pack lock`"))
        if require_validation:
            issues += self._check_validation()
        return issues

    def _check_validation(self) -> list[Issue]:
        where = os.path.relpath(self.validation_path(), self.root)
        v = self.read_validation()
        if v is None:
            return [Issue("error", where, "missing; run `vygl-rules pack test`")]
        out = []
        if v.get("pack_digest") != self.digest():
            out.append(Issue("error", where, "recorded for a different pack digest; rerun "
                             "`vygl-rules pack test`"))
        results = v.get("rules") or {}
        for e in self.entries():
            if e["status"] != "reviewed":
                continue
            r = results.get(e["id"])
            if not r:
                out.append(Issue("error", where, f"{e['id']}: no validation result"))
                continue
            for mode in r.get("semantic", []):
                if mode.get("status") != "pass":
                    out.append(Issue("error", where, f"{e['id']}: semantic tests "
                                     f"{mode.get('status')} on {mode.get('engine')}"))
            if not r.get("semantic"):
                out.append(Issue("error", where, f"{e['id']}: no semantic test run"))
            for ex in r.get("examples", []):
                if not ex.get("ok"):
                    out.append(Issue("error", where, f"{e['id']}: repair example "
                                     f"{ex.get('id')} did not validate: {ex.get('detail')}"))
        return out
