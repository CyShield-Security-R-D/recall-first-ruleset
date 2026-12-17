"""Assess a finding against its specification and evidence (vygl.assessment/1).

Two assessors share one normaliser:

* deterministic -- conditions the rule match establishes plus the spec's context
  checks over retrieved evidence. It never concludes "safe": the strongest thing it
  can say is that every condition is established.
* model -- a provider answers a versioned prompt; its claims are then normalised.

Normalisation (why a model cannot establish a fact by asserting it):
  N1 cited evidence ids must exist in the bundle; others are dropped
  N2 a "contradicted" condition or an effective mitigation needs a quote that occurs
     in a cited item and is code, not a comment -- otherwise it is not credited
  N3 a mitigation whose knowledge kind is invalid/insufficient is never effective;
     unknown or unlisted mitigations are not credited; a neutralisation condition
     (contradiction_requires_mitigation) is contradicted only through a credited one
  N4 "vulnerable" needs every condition established; "not_vulnerable" needs a
     supported contradiction; "not_applicable" needs a supported contradiction of an
     applicability condition. Unsupported verdicts become "unresolved" with the
     claim kept as ``lean`` for audit
  N5 provider failure, refusal, truncation or unparsable output is status=error
     with no verdict -- never a safe result
Every adjustment is listed in ``normalization``.

The assessment identity digests the finding, spec+class knowledge, evidence bundle,
provider/model, prompt template and adapter version; a cached assessment is reused
only on an exact identity match, and errors are never cached.
"""
from __future__ import annotations

import datetime as _dt
import json
import os
import re
import string
from importlib import resources

from .hashing import digest, sha256_bytes
from .knowledge import KnowledgeBase
from .providers import ModelRequest, Provider, ProviderError, estimate_cost

ADAPTER = "vygl-rules.assess/1"
PROMPTS = ("structured.v1", "conventional.v1")

_COMMENT = re.compile(r"^\s*(#|//|/\*|\*|<!--)")
_LINE_PREFIX = re.compile(r"^\s*\d+  ", re.M)


def _now() -> str:
    return _dt.datetime.now(_dt.timezone.utc).replace(microsecond=0).isoformat()


def load_prompt(name: str) -> tuple[str, str, str]:
    """(system, user template, sha256) of a versioned prompt."""
    if name not in PROMPTS:
        raise ValueError(f"unknown prompt {name!r}; known: {PROMPTS}")
    text = resources.files("vygl_rules").joinpath("prompts", f"{name}.md").read_text("utf-8")
    sys_part, user_part = text.split("<!-- user -->", 1)
    system = sys_part.replace("<!-- system -->", "").strip()
    return system, user_part.strip(), sha256_bytes(text.encode("utf-8"))


# ------------------------------------------------------------------ JSON schemas

def response_schema(prompt: str) -> dict:
    ev = {"type": "array", "items": {"type": "string"}}
    if prompt.startswith("conventional"):
        return {"type": "object", "additionalProperties": False,
                "required": ["verdict", "evidence", "quote", "confidence", "rationale"],
                "properties": {"verdict": {"enum": ["vulnerable", "not_vulnerable",
                                                    "not_applicable", "unresolved"]},
                               "evidence": ev, "quote": {"type": "string"},
                               "confidence": {"enum": ["low", "medium", "high"]},
                               "rationale": {"type": "string"}}}
    item = lambda extra: {"type": "object", "additionalProperties": False,  # noqa: E731
                          "required": ["ref", "evidence", "quote", "rationale"] + list(extra),
                          "properties": {"ref": {"type": "string"}, "evidence": ev,
                                         "quote": {"type": "string"},
                                         "rationale": {"type": "string"}, **extra}}
    return {"type": "object", "additionalProperties": False,
            "required": ["conditions", "mitigations", "verdict", "missing_context",
                         "confidence", "rationale"],
            "properties": {
                "conditions": {"type": "array", "items": item(
                    {"status": {"enum": ["established", "contradicted", "unresolved"]}})},
                "mitigations": {"type": "array", "items": item(
                    {"effective": {"enum": ["yes", "no", "unknown"]}})},
                "verdict": {"enum": ["vulnerable", "not_vulnerable", "not_applicable",
                                     "unresolved"]},
                "missing_context": {"type": "array", "items": {"type": "string"}},
                "confidence": {"enum": ["low", "medium", "high"]},
                "rationale": {"type": "string"}}}


# ------------------------------------------------------------------ rendering

def _fmt_range(r: dict | None) -> str:
    if not r:
        return "(none)"
    return f"{r['path']}:{r['start']}" + (f"-{r['end']}" if r["end"] != r["start"] else "")


def render_prompt(prompt: str, finding: dict, evidence: dict, kb: KnowledgeBase,
                  base_conditions: list[dict]) -> ModelRequest:
    system, tmpl, _ = load_prompt(prompt)
    cid, spec = kb.class_for_finding(finding)
    ev_text = "\n\n".join(
        f'<evidence id="{it["id"]}" kind="{it["kind"]}" path="{it["path"]}" '
        f'lines="{it["start"]}-{it["end"]}">\n{it["text"]}\n</evidence>'
        for it in evidence["items"]) or "(no evidence items were collected)"
    missing = [f"- {r['id']} ({r['kind']}): {r['status']}" + (f" -- {r['detail']}" if r.get(
        "detail") else "") for r in evidence["requests"] if r["status"] != "found"]
    if missing:
        ev_text += "\n\nRequests that returned nothing or were cut short:\n" + "\n".join(missing)
    values = {"rule_id": finding["rule"]["id"], "severity": finding["rule"]["severity"],
              "author_confidence": finding["rule"]["author_confidence"],
              "location": _fmt_range(finding["location"]), "message": finding["rule"]["message"],
              "observation": finding["observation"], "evidence": ev_text}
    flow = finding.get("flow") or {}
    values["flow"] = "(the engine reported no trace)" if not flow else "\n".join(
        [f"- source {_fmt_range(flow.get('source'))}: {(flow.get('source') or {}).get('text', '')}"]
        + [f"- step {_fmt_range(s)}: {s.get('text', '')}" for s in flow.get("steps", [])]
        + [f"- sink {_fmt_range(flow.get('sink'))}"])
    if cid:
        cls = kb.classes[cid]
        values["class_title"] = cls["title"]
        values["class_summary"] = cls["summary"] + ("" if spec else (
            "\n\n(This rule has no specification: only class-level knowledge is available, "
            "and the match itself establishes none of the conditions below.)"))
        by_ref = {c["ref"]: c for c in base_conditions}
        lines = []
        for c in cls["conditions"]:
            ref = f"{cid}#{c['id']}"
            b = by_ref.get(ref, {})
            lines.append(f"- {ref}{' [applicability]' if c.get('applicability') else ''}: "
                         f"{c['statement']}\n  by the match: {b.get('status', 'unresolved')}"
                         f" -- {b.get('rationale', '')}")
        values["conditions"] = "\n".join(lines)
        handling = {m["ref"]: m for m in (spec.doc.get("mitigations", []) if spec else [])}
        mlines = []
        for m in cls["mitigations"]:
            ref = f"{cid}#{m['id']}"
            h = handling.get(ref)
            mlines.append(f"- {ref} [{m['kind']}]: {m['statement']}" +
                          (f"\n  limitations: {'; '.join(m.get('limitations', []))}"
                           if m.get("limitations") else "") +
                          (f"\n  this rule: {h['rule_handling']} -- {h['note']}" if h else ""))
        values["mitigations"] = "\n".join(mlines)
        values["limitations"] = "\n".join(f"- [{x['kind']}] {x['statement']}"
                                          for x in spec.doc.get("limitations", [])) if spec \
            else "(no specification)"
        values["context_questions"] = "\n".join(f"- {c['id']}: {c['question']}"
                                                for c in spec.doc["context"]) if spec \
            else "(no specification)"
    else:
        values.update({"class_title": "(no specification)", "class_summary": "",
                       "conditions": "(none)", "mitigations": "(none)", "limitations": "(none)",
                       "context_questions": "(none)"})
    checks = evidence.get("checks") or []
    values["checks"] = "\n".join(f"- {c['id']}: {c['condition']} -> {c['status']} "
                                 f"(evidence {', '.join(c['evidence'])})" for c in checks) or "(none)"
    user = string.Template(tmpl).safe_substitute(values)
    return ModelRequest(system=system, user=user, schema=response_schema(prompt),
                        meta={"rule": finding["rule"]["id"], "path": finding["location"]["path"],
                              "line": finding["location"]["start"], "finding": finding["id"]})


# ---------------------------------------------------------------- base & parse

def base_conditions(finding: dict, evidence: dict, kb: KnowledgeBase) -> list[dict]:
    """What the match and deterministic checks establish, per class condition."""
    cid, spec = kb.class_for_finding(finding)
    if not cid:
        return []
    cls = kb.classes[cid]
    from_match = {c["ref"]: c for c in finding.get("conditions", [])}
    out = []
    for c in cls["conditions"]:
        ref = f"{cid}#{c['id']}"
        m = from_match.get(ref, {})
        status, basis, ev, why = "unresolved", "none", [], m.get("note", "") or (
            "" if spec else "no specification: the match establishes nothing by itself")
        if m.get("status") == "established":
            status, basis = "established", "rule-match"
        for chk in evidence.get("checks") or []:
            if chk["condition"] == ref and chk["status"] == "established" and status != "established":
                status, basis, ev = "established", "check", list(chk["evidence"])
                why = f"check {chk['id']}: {chk.get('note', '')}"
        out.append({"ref": ref, "status": status, "basis": basis, "evidence": ev,
                    "rationale": why[:1000]})
    return out


def parse_json(text: str) -> dict:
    t = text.strip()
    fence = re.search(r"```(?:json)?\s*(\{.*\})\s*```", t, re.S)
    if fence:
        t = fence.group(1)
    elif not t.startswith("{"):
        first, last = t.find("{"), t.rfind("}")
        if first < 0 or last <= first:
            raise ValueError("no JSON object in the response")
        t = t[first:last + 1]
    obj = json.loads(t)
    if not isinstance(obj, dict):
        raise ValueError("response is not a JSON object")
    return obj


def _code_quote_in(quote: str, items: list[dict]) -> bool:
    """N2: the quote occurs in a cited item and contains a non-comment code line."""
    q = (quote or "").strip()
    if len(q) < 3:
        return False
    code_lines = [x for x in q.splitlines() if x.strip()]
    if not code_lines or all(_COMMENT.match(x) for x in code_lines):
        return False
    norm_q = " ".join(q.split())
    for it in items:
        body = _LINE_PREFIX.sub("", it["text"])
        if norm_q in " ".join(body.split()):
            # the quote must not sit inside a comment line of the item
            for line in body.splitlines():
                if any(" ".join(cl.split()) in " ".join(line.split()) for cl in code_lines[:1]):
                    if not _COMMENT.match(line):
                        return True
    return False


# ----------------------------------------------------------------- normaliser

def normalize(raw: dict, prompt: str, finding: dict, evidence: dict, kb: KnowledgeBase,
              base: list[dict]) -> dict:
    notes: list[dict] = []
    items = {it["id"]: it for it in evidence["items"]}
    cid, spec = kb.class_for_finding(finding)
    cls = kb.classes.get(cid) if cid else None
    applic = {f"{cid}#{c['id']}" for c in cls["conditions"] if c.get("applicability")} \
        if cls else set()

    def valid_ids(ids, where):
        ids = [str(i) for i in (ids or []) if isinstance(i, (str, int))]
        good = [i for i in ids if i in items]
        for bad in sorted(set(ids) - set(good)):
            notes.append({"code": "N1-dangling-evidence", "detail": f"{where}: {bad} is not in "
                          "the evidence bundle"})
        return good

    conds = {c["ref"]: dict(c) for c in base}
    mitigations_out = []
    claimed = str(raw.get("verdict", "")).strip()
    if claimed not in ("vulnerable", "not_vulnerable", "not_applicable", "unresolved"):
        raise ValueError(f"invalid verdict {claimed!r}")

    if prompt.startswith("conventional"):
        ev = valid_ids(raw.get("evidence"), "verdict")
        quote_ok = _code_quote_in(str(raw.get("quote", "")), [items[i] for i in ev])
        verdict = claimed
        if claimed in ("not_vulnerable", "not_applicable") and not (ev and quote_ok):
            notes.append({"code": "N4-unsupported-verdict",
                          "detail": f"{claimed} without cited code evidence"})
            verdict = "unresolved"
        if claimed == "vulnerable" and not ev:
            notes.append({"code": "N4-unsupported-verdict", "detail": "vulnerable without "
                          "cited evidence"})
            verdict = "unresolved"
        lean = "none" if verdict == claimed else (
            "vulnerable" if claimed == "vulnerable" else "not_vulnerable")
        return {"verdict": verdict, "lean": lean, "conditions": list(conds.values()),
                "mitigations": [], "normalization": notes,
                "missing_context": [], "rationale": str(raw.get("rationale", ""))[:4000],
                "model_confidence": raw.get("confidence") if raw.get("confidence") in (
                    "low", "medium", "high") else None}

    needs_mitigation = {f"{cid}#{c['id']}" for c in cls["conditions"]
                        if c.get("contradiction_requires_mitigation")} if cls else set()
    # ---- structured: mitigations first, so contradictions can be checked against them
    credited: dict[str, list[str]] = {}     # condition ref -> evidence of a credited mitigation
    for m in raw.get("mitigations") or []:
        if not isinstance(m, dict):
            continue
        ref = str(m.get("ref", ""))
        eff = m.get("effective")
        eff = {"yes": True, "no": False}.get(eff, eff if isinstance(eff, bool) else "unknown")
        ev = valid_ids(m.get("evidence"), ref)
        known = kb.class_item(ref, "mitigations") if cid and ref.startswith(cid + "#") \
            else None
        out = {"ref": ref if known else "unlisted", "effective": eff, "evidence": ev,
               "rationale": str(m.get("rationale", ""))[:1000]}
        if eff is True:
            if known is None:
                notes.append({"code": "N3-unlisted-mitigation",
                              "detail": f"{ref!r} is not in the knowledge base; not credited"})
                out["effective"] = "unknown"
            elif known["kind"] in ("invalid", "insufficient"):
                notes.append({"code": "N3-knowledge-rejects-mitigation",
                              "detail": f"{ref} is {known['kind']}; not credited"})
                out["effective"] = False
            elif not (ev and _code_quote_in(str(m.get("quote", "")), [items[i] for i in ev])):
                notes.append({"code": "N2-unsupported-mitigation",
                              "detail": f"{ref} claimed effective without a code quote"})
                out["effective"] = "unknown"
            else:
                if known["kind"] == "conditional":
                    notes.append({"code": "conditional-mitigation",
                                  "detail": f"{ref} credited; its preconditions are not "
                                            "machine-checked: " + "; ".join(
                                                known.get("preconditions", []))[:300]})
                for a in known.get("addresses", []):
                    credited.setdefault(f"{cid}#{a}", []).extend(ev)
        mitigations_out.append(out)
    for aref, ev in credited.items():
        if aref in conds:
            conds[aref] = {"ref": aref, "status": "contradicted", "basis": "evidence",
                           "evidence": sorted(set(ev)), "rationale": "credited mitigation"}
    # ---- structured: conditions
    for c in raw.get("conditions") or []:
        if not isinstance(c, dict):
            continue
        ref = str(c.get("ref", ""))
        if ref not in conds:
            notes.append({"code": "N1-unknown-condition", "detail": f"{ref!r} is not a "
                          "condition of this finding's class"})
            continue
        ev = valid_ids(c.get("evidence"), ref)
        st = c.get("status")
        cur = conds[ref]
        if st == "established":
            if cur["status"] == "contradicted":
                notes.append({"code": "N4-inconsistent", "detail": f"{ref} claimed established "
                              "but a credited mitigation contradicts it"})
            elif ev:
                if cur["status"] != "established":
                    conds[ref] = {"ref": ref, "status": "established", "basis": "evidence",
                                  "evidence": ev, "rationale": str(c.get("rationale", ""))[:1000]}
            elif cur["status"] != "established":
                notes.append({"code": "N1-unsupported-claim",
                              "detail": f"{ref} established without evidence"})
        elif st == "contradicted":
            if cur["status"] == "contradicted":
                continue  # already contradicted by a credited mitigation
            if ref in needs_mitigation:
                notes.append({"code": "N3-contradiction-needs-credited-mitigation",
                              "detail": f"{ref} can only be contradicted by an effective valid "
                                        "or conditional mitigation from the knowledge base"})
            elif ev and _code_quote_in(str(c.get("quote", "")), [items[i] for i in ev]):
                if cur["basis"] in ("rule-match", "check"):
                    notes.append({"code": "overrides-" + cur["basis"],
                                  "detail": f"{ref} contradicted by evidence despite "
                                            f"{cur['basis']}"})
                conds[ref] = {"ref": ref, "status": "contradicted", "basis": "evidence",
                              "evidence": ev, "rationale": str(c.get("rationale", ""))[:1000]}
            else:
                notes.append({"code": "N2-unsupported-contradiction",
                              "detail": f"{ref} contradicted without a code quote from cited "
                                        "evidence"})

    # ---- verdict (N4)
    statuses = {r: c["status"] for r, c in conds.items()}
    contradicted = [r for r, s in statuses.items() if s == "contradicted"]
    verdict = claimed
    if claimed == "vulnerable":
        if contradicted:
            notes.append({"code": "N4-inconsistent", "detail": "vulnerable while "
                          f"{contradicted} are contradicted"})
            verdict = "unresolved"
        elif any(s != "established" for s in statuses.values()):
            notes.append({"code": "N4-unsupported-verdict", "detail": "vulnerable but not every "
                          "condition is established: " + ", ".join(
                              r for r, s in statuses.items() if s != "established")})
            verdict = "unresolved"
    elif claimed == "not_vulnerable":
        if not [r for r in contradicted if r not in applic]:
            notes.append({"code": "N4-unsupported-verdict",
                          "detail": "not_vulnerable without a supported contradiction"})
            verdict = "unresolved" if not [r for r in contradicted if r in applic] else \
                "not_applicable"
    elif claimed == "not_applicable":
        if not [r for r in contradicted if r in applic]:
            notes.append({"code": "N4-unsupported-verdict",
                          "detail": "not_applicable without a supported contradiction of an "
                                    "applicability condition"})
            verdict = "unresolved"
    lean = "none"
    if verdict == "unresolved" and claimed != "unresolved":
        lean = "vulnerable" if claimed == "vulnerable" else "not_vulnerable"
    return {"verdict": verdict, "lean": lean, "conditions": list(conds.values()),
            "mitigations": mitigations_out, "normalization": notes,
            "missing_context": [str(x)[:300] for x in (raw.get("missing_context") or [])][:20],
            "rationale": str(raw.get("rationale", ""))[:4000],
            "model_confidence": raw.get("confidence") if raw.get("confidence") in (
                "low", "medium", "high") else None}


# ---------------------------------------------------------------- assessment

def _completeness(evidence: dict, spec) -> dict:
    if evidence["strategy"] == "rule-directed" and spec:
        req = [c["id"] for c in spec.doc["context"]]
        found = sorted({r["id"] for r in evidence["requests"] if r["status"] == "found"})
    else:
        req = sorted({r["id"] for r in evidence["requests"]})
        found = sorted({r["id"] for r in evidence["requests"] if r["status"] == "found"})
    missing = [r for r in req if r not in found]
    status = "complete" if not missing else ("none" if not found else "partial")
    return {"status": status, "requested": req, "found": found, "missing": missing}


def identity(finding: dict, evidence: dict, kb: KnowledgeBase, provider: Provider | None,
             prompt: str | None) -> dict:
    cid, spec = kb.class_for_finding(finding)
    if provider is None:
        assessor = {"kind": "deterministic", "adapter": ADAPTER, "provider": None,
                    "model": None, "prompt": None, "prompt_sha256": None}
    else:
        ident = provider.identity()
        assessor = {"kind": "model", "adapter": ADAPTER, "provider": ident.get("provider"),
                    "model": ident.get("model"), "prompt": prompt,
                    "prompt_sha256": load_prompt(prompt)[2],
                    "parameters": {k: v for k, v in ident.items()
                                   if k not in ("provider", "model")}}
    body = {"finding": finding["id"], "spec_sha256": spec.sha256 if spec else None,
            "knowledge_sha256": spec.knowledge_sha256 if spec else kb.class_sha256(cid),
            "evidence_digest": evidence["digest"], "assessor": assessor}
    return {"digest": digest(body), **body}


def assess(finding: dict, evidence: dict, kb: KnowledgeBase, provider: Provider | None = None,
           prompt: str = "structured.v1", cache_dir: str | None = None) -> dict:
    ident = identity(finding, evidence, kb, provider, prompt)
    if cache_dir:
        p = os.path.join(cache_dir, f"{ident['digest']}.json")
        if os.path.isfile(p):
            with open(p, encoding="utf-8") as f:
                cached = json.load(f)
            if cached.get("identity", {}).get("digest") == ident["digest"]:
                cached["cached"] = True
                return cached
    spec = kb.spec_for_rule(finding["rule"]["id"])
    base = base_conditions(finding, evidence, kb)
    out = {"schema": "vygl.assessment/1", "finding": finding["id"], "identity": ident,
           "status": "completed", "error": None, "verdict": None, "lean": "none",
           "conditions": base, "mitigations": [], "missing_context": [],
           "model_confidence": None, "evidence_completeness": _completeness(evidence, spec),
           "rationale": "", "raw": None, "normalization": [], "created": _now()}
    out["missing_context"] = [f"{m}: evidence request did not return context"
                              for m in out["evidence_completeness"]["missing"]]
    if provider is None:
        statuses = [c["status"] for c in base]
        if base and all(s == "established" for s in statuses):
            out["verdict"] = "vulnerable"
            out["rationale"] = "Every condition is established by the match or a check."
        else:
            out["verdict"] = "unresolved"
            out["rationale"] = ("The deterministic assessor only establishes conditions; "
                                "unresolved: " + ", ".join(c["ref"] for c in base
                                                           if c["status"] != "established"))
        out["missing_context"] += [f"{c['ref']}: not established" for c in base
                                   if c["status"] != "established"]
        _store(cache_dir, out)
        return out

    req = render_prompt(prompt, finding, evidence, kb, base)
    try:
        resp = provider.complete(req)
    except ProviderError as e:
        return _error(out, e.kind, str(e))
    usage = dict(resp.usage)
    usage["cost_usd"] = estimate_cost(resp.served_model or ident["assessor"]["model"], usage)
    out["usage"] = {k: v for k, v in usage.items()
                    if k in ("input_tokens", "output_tokens", "latency_ms", "cost_usd")}
    if resp.served_model and ident["assessor"]["model"] and \
            resp.served_model != ident["assessor"]["model"]:
        out["normalization"].append({"code": "served-by-other-model",
                                     "detail": f"requested {ident['assessor']['model']}, "
                                               f"served by {resp.served_model}"})
    try:
        raw = parse_json(resp.text)
        out["raw"] = raw
        norm = normalize(raw, prompt, finding, evidence, kb, base)
    except (ValueError, json.JSONDecodeError) as e:
        out["raw"] = {"text": resp.text[:4000]}
        return _error(out, "malformed-output", f"unusable model output: {e}")
    out["normalization"] += norm.pop("normalization")
    extra_missing = norm.pop("missing_context")
    out.update(norm)
    out["missing_context"] += extra_missing
    _store(cache_dir, out)
    return out


def _error(out: dict, kind: str, message: str) -> dict:
    out.update({"status": "error", "verdict": None, "lean": "none",
                "error": {"kind": kind if kind in (
                    "provider-unavailable", "provider-error", "timeout", "malformed-output",
                    "no-recorded-response", "budget-exhausted", "configuration")
                    else "provider-error", "message": message[:1000]}})
    return out


def _store(cache_dir: str | None, out: dict) -> None:
    if not cache_dir or out["status"] != "completed":
        return
    os.makedirs(cache_dir, exist_ok=True)
    p = os.path.join(cache_dir, f"{out['identity']['digest']}.json")
    with open(p, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
