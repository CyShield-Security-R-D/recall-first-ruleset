"""Load and cross-check class knowledge, rule specs and the rules they describe.

Authority split (one representation per fact):
    rule YAML        executable logic, id, severity, author confidence, CWE, message,
                     references, provenance (and a `vygl_spec` pointer to its spec)
    class record     conditions, mitigations and repairs true of the class
    spec             everything bound to one rule: applicability, observation,
                     which conditions a match establishes, context, mitigation
                     handling, limitations, repair examples, engine modes, tests, review
Generated documentation joins these; nothing is copied between them.
"""
from __future__ import annotations

import glob
import os
import re
from dataclasses import dataclass, field

import yaml

from . import contracts
from .hashing import digest, sha256_file


@dataclass
class Rule:
    id: str
    path: str                  # repo-relative
    doc: dict                  # the single rule mapping
    sha256: str

    @property
    def metadata(self) -> dict:
        return self.doc.get("metadata") or {}

    @property
    def severity(self) -> str:
        return self.doc.get("severity", "")

    @property
    def confidence(self) -> str:
        return self.metadata.get("confidence", "")

    @property
    def languages(self) -> list[str]:
        return list(self.doc.get("languages") or [])

    @property
    def cwe(self) -> list[str]:
        v = self.metadata.get("cwe") or []
        return v if isinstance(v, list) else [v]


@dataclass
class Spec:
    id: str
    path: str                  # repo-relative
    doc: dict
    sha256: str                # of the spec file
    knowledge_sha256: str = ""  # of (spec, class record) together

    @property
    def cls(self) -> str:
        return self.doc["class"]


@dataclass
class Issue:
    level: str                 # error | warning
    where: str
    message: str

    def __str__(self) -> str:
        return f"{self.level}: {self.where}: {self.message}"


@dataclass
class KnowledgeBase:
    root: str
    classes: dict[str, dict] = field(default_factory=dict)
    class_paths: dict[str, str] = field(default_factory=dict)
    specs: dict[str, Spec] = field(default_factory=dict)
    load_issues: list[Issue] = field(default_factory=list)

    # ------------------------------------------------------------------ loading
    @classmethod
    def load(cls, root: str) -> "KnowledgeBase":
        kb = cls(root=root)
        for p in sorted(glob.glob(os.path.join(root, "knowledge", "classes", "*.yaml"))):
            rel = os.path.relpath(p, root)
            doc = _yaml(p, kb.load_issues, rel)
            if doc is None:
                continue
            for e in contracts.errors(doc, "vygl.knowledge.class/1"):
                kb.load_issues.append(Issue("error", rel, e))
            cid = doc.get("id")
            if cid in kb.classes:
                kb.load_issues.append(Issue("error", rel, f"duplicate class id {cid}"))
            kb.classes[cid] = doc
            kb.class_paths[cid] = rel
        for p in sorted(glob.glob(os.path.join(root, "knowledge", "specs", "**", "*.yaml"),
                                  recursive=True)):
            rel = os.path.relpath(p, root)
            doc = _yaml(p, kb.load_issues, rel)
            if doc is None:
                continue
            for e in contracts.errors(doc, "vygl.spec/1"):
                kb.load_issues.append(Issue("error", rel, e))
            sid = doc.get("id")
            if sid in kb.specs:
                kb.load_issues.append(Issue("error", rel, f"duplicate spec id {sid}"))
            spec = Spec(id=sid, path=rel, doc=doc, sha256=sha256_file(p))
            cpath = kb.class_paths.get(doc.get("class"))
            spec.knowledge_sha256 = digest([spec.sha256, sha256_file(
                os.path.join(root, cpath)) if cpath else None])
            kb.specs[sid] = spec
        return kb

    def rule(self, rel_path: str) -> Rule | None:
        full = os.path.join(self.root, rel_path)
        if not os.path.isfile(full):
            return None
        with open(full, encoding="utf-8") as f:
            doc = yaml.safe_load(f) or {}
        rules = doc.get("rules") or []
        if len(rules) != 1:
            return None
        return Rule(id=rules[0].get("id", ""), path=rel_path, doc=rules[0],
                    sha256=sha256_file(full))

    def spec_for_rule(self, rule_id: str) -> Spec | None:
        return self.specs.get(rule_id)

    def class_for_finding(self, finding: dict) -> tuple[str | None, Spec | None]:
        """The class record that applies to a finding: its spec's class when the rule has
        a spec, otherwise the class whose CWE (or related CWE) the finding carries."""
        spec = self.spec_for_rule(finding["rule"]["id"])
        if spec:
            return spec.cls, spec
        cwes = set()
        for c in finding["rule"].get("cwe") or []:
            m = re.search(r"(\d+)", str(c))
            if m:
                cwes.add(int(m.group(1)))
        for cid, c in sorted(self.classes.items()):
            if cwes & set(c.get("cwe", [])):
                return cid, None
        for cid, c in sorted(self.classes.items()):
            if cwes & set(c.get("related_cwe", [])):
                return cid, None
        return None, None

    def class_sha256(self, cid: str | None) -> str | None:
        if not cid or cid not in self.class_paths:
            return None
        return sha256_file(os.path.join(self.root, self.class_paths[cid]))

    def class_item(self, ref: str, kind: str) -> dict | None:
        """Resolve '<class>#<id>' in the class's conditions/mitigations/repairs."""
        if "#" not in ref:
            return None
        cid, item = ref.split("#", 1)
        for x in (self.classes.get(cid) or {}).get(kind, []) or []:
            if x.get("id") == item:
                return x
        return None

    # --------------------------------------------------------------- validation
    def validate(self) -> list[Issue]:
        issues = list(self.load_issues)
        for cid, c in self.classes.items():
            issues += self._check_class(cid, c)
        for sid, spec in self.specs.items():
            issues += self._check_spec(spec)
        return issues

    def _check_class(self, cid: str, c: dict) -> list[Issue]:
        out, where = [], self.class_paths.get(cid, cid)
        cond_ids = [x["id"] for x in c.get("conditions", [])]
        mit_ids = [x["id"] for x in c.get("mitigations", [])]
        rep_ids = [x["id"] for x in c.get("repairs", [])]
        for name, ids in (("condition", cond_ids), ("mitigation", mit_ids), ("repair", rep_ids)):
            dup = {i for i in ids if ids.count(i) > 1}
            if dup:
                out.append(Issue("error", where, f"duplicate {name} ids {sorted(dup)}"))
        for m in c.get("mitigations", []):
            for a in m.get("addresses", []) or []:
                if a not in cond_ids:
                    out.append(Issue("error", where,
                                     f"mitigation {m['id']} addresses unknown condition {a}"))
            if m.get("kind") in ("valid", "conditional") and not m.get("addresses"):
                out.append(Issue("error", where, f"{m['kind']} mitigation {m['id']} must "
                                 "name the condition(s) it addresses"))
        known = set(cond_ids) | set(mit_ids) | set(rep_ids)
        for r in c.get("references", []):
            for s in r.get("supports", []) or []:
                if s not in known:
                    out.append(Issue("error", where, f"reference {r['url']} supports unknown "
                                     f"id {s}"))
        return out

    def _check_spec(self, spec: Spec) -> list[Issue]:
        out, where, d = [], spec.path, spec.doc
        root = self.root
        rule = self.rule(d.get("rule", ""))
        if rule is None:
            out.append(Issue("error", where, f"rule file {d.get('rule')} missing or not a "
                             "single-rule file"))
        else:
            if rule.id != spec.id:
                out.append(Issue("error", where, f"spec id {spec.id} != rule id {rule.id}"))
            ptr = rule.metadata.get("vygl_spec")
            if ptr != spec.path:
                out.append(Issue("error", where, f"rule metadata.vygl_spec is {ptr!r}; "
                                 f"expected {spec.path!r}"))
            langs = {str(x) for x in rule.languages}
            if not set(d["applicability"]["languages"]) <= langs:
                out.append(Issue("error", where, "applicability.languages "
                                 f"{d['applicability']['languages']} not in rule languages "
                                 f"{sorted(langs)}"))
        cls = self.classes.get(d.get("class"))
        if cls is None:
            out.append(Issue("error", where, f"unknown class {d.get('class')}"))
            return out
        class_conds = {x["id"] for x in cls["conditions"]}
        ctx_ids = [x["id"] for x in d.get("context", [])]
        if len(set(ctx_ids)) != len(ctx_ids):
            out.append(Issue("error", where, "duplicate context ids"))
        seen = []
        for c in d.get("conditions", []):
            ok = self._ref(c["ref"], d["class"], "conditions")
            if not ok:
                out.append(Issue("error", where, f"dangling condition ref {c['ref']}"))
            seen.append(c["ref"].split("#", 1)[-1])
            for r in c.get("resolved_by", []) or []:
                if r not in ctx_ids:
                    out.append(Issue("error", where, f"condition {c['ref']} resolved_by "
                                     f"unknown context {r}"))
        missing = class_conds - set(seen)
        if missing:
            out.append(Issue("error", where, f"class conditions not covered: {sorted(missing)}"))
        dup = {x for x in seen if seen.count(x) > 1}
        if dup:
            out.append(Issue("error", where, f"conditions listed twice: {sorted(dup)}"))
        bindings = set((d.get("observation") or {}).get("bindings", {}) or {})
        for ctx in d.get("context", []):
            for r in ctx.get("retrieve", []):
                if r["kind"] == "binding-definition" and r.get("binding") not in bindings:
                    out.append(Issue("error", where, f"context {ctx['id']} retrieves "
                                     f"undeclared binding {r.get('binding')}"))
            for chk in ctx.get("checks", []) or []:
                if not self._ref(chk["effect"]["condition"], d["class"], "conditions"):
                    out.append(Issue("error", where, f"check {chk['id']} targets unknown "
                                     f"condition {chk['effect']['condition']}"))
                try:
                    re.compile(chk["pattern"], re.M)
                except re.error as e:
                    out.append(Issue("error", where, f"check {chk['id']} bad regex: {e}"))
                if chk["effect"]["status"] == "contradicted":
                    out.append(Issue("warning", where, f"check {chk['id']} contradicts a "
                                     "condition from a regex; keep such checks conservative"))
        for m in d.get("mitigations", []):
            if not self._ref(m["ref"], d["class"], "mitigations"):
                out.append(Issue("error", where, f"dangling mitigation ref {m['ref']}"))
        rep = d.get("repair") or {}
        for s in rep.get("strategies", []):
            if not self._ref(s, d["class"], "repairs"):
                out.append(Issue("error", where, f"dangling repair strategy {s}"))
        for ex in rep.get("examples", []):
            if not self._ref(ex["strategy"], d["class"], "repairs"):
                out.append(Issue("error", where, f"example {ex['id']} strategy {ex['strategy']} "
                                 "unknown"))
            for k in ("vulnerable", "repaired", "security_tests", "behavior_tests"):
                if not os.path.isfile(os.path.join(root, ex["dir"], ex[k])):
                    out.append(Issue("error", where, f"example {ex['id']}: {ex['dir']}/{ex[k]} "
                                     "missing"))
        tests = d.get("tests") or {}
        for f in [tests.get("fixture")] + list(tests.get("semantic", []) or []) + list(
                tests.get("probes", []) or []):
            if f and not os.path.isfile(os.path.join(root, f)):
                out.append(Issue("error", where, f"test file {f} missing"))
        for lim in d.get("limitations", []):
            t = lim.get("test")
            if t and not os.path.isfile(os.path.join(root, t.split(" ")[0])):
                out.append(Issue("error", where, f"limitation test {t} missing"))
        return out

    def _ref(self, ref: str, cls: str, kind: str) -> bool:
        return ref.split("#", 1)[0] == cls and self.class_item(ref, kind) is not None


def _yaml(path: str, issues: list, rel: str):
    try:
        with open(path, encoding="utf-8") as f:
            return yaml.safe_load(f)
    except (OSError, yaml.YAMLError) as e:
        issues.append(Issue("error", rel, f"unreadable: {e}"))
        return None
