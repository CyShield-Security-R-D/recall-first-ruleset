"""Export findings/assessments as SARIF 2.1.0 and render investigation reports.

SARIF carries the standard fields (rule, level, location, code flow) so existing
viewers work; everything vygl-specific (spec/pack identity, condition statuses,
the assessment verdict and its evidence) is under ``properties.vygl``. The
Markdown report is written for a person deciding what to do next: what was
observed, which conditions are established, what is contradicted, and what is
still missing.
"""
from __future__ import annotations

from . import __version__

LEVEL = {"ERROR": "error", "WARNING": "warning", "INFO": "note"}


def _loc(r: dict) -> dict:
    return {"physicalLocation": {"artifactLocation": {"uri": r["path"]},
                                 "region": {"startLine": r["start"], "endLine": r["end"]}}}


def sarif(scan: dict, assessments: dict[str, dict] | None = None) -> dict:
    assessments = assessments or {}
    rules, seen = [], set()
    results = []
    for f in scan["findings"]:
        rid = f["rule"]["id"]
        if rid not in seen:
            seen.add(rid)
            rules.append({"id": rid, "shortDescription": {"text": rid},
                          "fullDescription": {"text": f["rule"]["message"][:1000]},
                          "properties": {"cwe": f["rule"]["cwe"],
                                         "author_confidence": f["rule"]["author_confidence"],
                                         "spec": f["rule"].get("spec")}})
        res = {"ruleId": rid, "level": LEVEL.get(f["rule"]["severity"], "warning"),
               "message": {"text": f["observation"][:2000]},
               "locations": [_loc(f["location"])],
               "partialFingerprints": {"vyglFinding/v1": f["id"]},
               "properties": {"vygl": {"finding": f["id"], "conditions": f["conditions"],
                                       "pack": f["rule"].get("pack"),
                                       "source_sha256": f["source"]["sha256"]}}}
        flow = f.get("flow")
        if flow and flow.get("sink"):
            steps = ([flow["source"]] if flow.get("source") else []) + flow.get("steps", []) + [
                flow["sink"]]
            res["codeFlows"] = [{"threadFlows": [{"locations": [
                {"location": {**_loc(s), "message": {"text": s.get("text", "")[:200]}}}
                for s in steps]}]}]
        a = assessments.get(f["id"])
        if a:
            res["properties"]["vygl"]["assessment"] = {
                "status": a["status"], "verdict": a["verdict"], "lean": a.get("lean"),
                "error": a.get("error"), "identity": a["identity"]["digest"],
                "assessor": a["identity"]["assessor"],
                "conditions": [{k: c[k] for k in ("ref", "status", "basis", "evidence")}
                               for c in a["conditions"]],
                "evidence_completeness": a["evidence_completeness"]["status"]}
        results.append(res)
    return {"$schema": "https://json.schemastore.org/sarif-2.1.0.json", "version": "2.1.0",
            "runs": [{"tool": {"driver": {"name": "vygl-rules", "version": __version__,
                                          "informationUri": "https://github.com/vygl/vygl-rules",
                                          "rules": rules}},
                      "results": results,
                      "properties": {"vygl": {"pack": scan.get("pack"),
                                              "engine": scan.get("engine"),
                                              "targets": scan.get("targets"),
                                              "scan_problems": scan.get("scan_problems")}}}]}


def _ev_line(ids, items) -> str:
    return ", ".join(f"{i} ({items[i]['path']}:{items[i]['start']}-{items[i]['end']})"
                     if i in items else i for i in ids) or "none"


def investigation_markdown(scan: dict, bundles: dict, assessments: dict) -> str:
    L = ["# Investigation report", ""]
    L.append(f"- Root: `{scan['root']}`")
    if scan.get("pack"):
        p = scan["pack"]
        L.append(f"- Pack: `{p['ref']}`")
    e = scan.get("engine") or {}
    L.append(f"- Engine: {e.get('name')} {e.get('version')} {' '.join(e.get('flags', []))}")
    t = scan.get("targets") or {}
    L.append(f"- Targets: " + ", ".join(f"{k} {v}" for k, v in t.items() if v))
    for p in scan.get("scan_problems") or []:
        L.append(f"- **Scan problem:** {p}")
    counts: dict[str, int] = {}
    for a in assessments.values():
        k = a["verdict"] if a["status"] == "completed" else f"error ({a['error']['kind']})"
        counts[k] = counts.get(k, 0) + 1
    L.append(f"- Findings: {len(scan['findings'])}; assessments: " +
             (", ".join(f"{k} {v}" for k, v in sorted(counts.items())) or "none"))
    L.append("")
    L.append("Verdicts are only as strong as their cited evidence; `unresolved` means the "
             "evidence did not settle it, not that the code is safe.")
    for f in scan["findings"]:
        a = assessments.get(f["id"])
        b = bundles.get(f["id"]) or {"items": [], "requests": []}
        items = {it["id"]: it for it in b["items"]}
        loc = f["location"]
        L += ["", f"## `{f['rule']['id']}` at `{loc['path']}:{loc['start']}`", ""]
        L.append(f"- Finding `{f['id']}` · severity {f['rule']['severity']} · author "
                 f"confidence {f['rule']['author_confidence']}")
        if a:
            ident = a["identity"]["assessor"]
            who = ident["kind"] + (f" ({ident.get('provider')}:{ident.get('model')}, "
                                   f"{ident.get('prompt')})" if ident["kind"] == "model" else "")
            if a["status"] == "error":
                L.append(f"- **Assessment: error** ({a['error']['kind']}): "
                         f"{a['error']['message'][:300]} -- no verdict; treat the finding "
                         "as open")
            else:
                lean = f", lean {a['lean']}" if a.get("lean") not in (None, "none") else ""
                conf = f", model confidence {a['model_confidence']}" if a.get(
                    "model_confidence") else ""
                L.append(f"- **Assessment: {a['verdict']}**{lean} by {who}{conf}; evidence "
                         f"completeness {a['evidence_completeness']['status']}")
        L += ["", f"**Observation.** {f['observation']}", ""]
        snippet = (loc.get("text") or "").strip()
        if snippet:
            L += ["```", snippet, "```", ""]
        flow = f.get("flow")
        if flow:
            L.append("**Dataflow (engine trace).** " + " → ".join(
                f"`{s.get('text', '')[:60]}` ({s['path']}:{s['start']})"
                for s in ([flow["source"]] if flow.get("source") else []) +
                flow.get("steps", []) + ([flow["sink"]] if flow.get("sink") else [])))
            L.append("")
        if a:
            L.append("| Condition | Status | Basis | Evidence |")
            L.append("|---|---|---|---|")
            for c in a["conditions"]:
                L.append(f"| `{c['ref']}` | {c['status']} | {c['basis']} | "
                         f"{_ev_line(c['evidence'], items)} |")
            L.append("")
            for m in a.get("mitigations") or []:
                L.append(f"- Mitigation `{m['ref']}`: effective {m['effective']} "
                         f"(evidence {_ev_line(m['evidence'], items)})")
            if a.get("rationale"):
                L += ["", f"**Rationale.** {a['rationale'][:1500]}"]
            if a.get("missing_context"):
                L += ["", "**Missing information:**"] + [f"- {m}" for m in a["missing_context"]]
            if a.get("normalization"):
                L += ["", "**Normalisation applied:**"] + [
                    f"- `{n['code']}`: {n['detail']}" for n in a["normalization"]]
        miss = [r for r in b["requests"] if r["status"] != "found"]
        if miss:
            L += ["", "**Context requests without results:** " + "; ".join(
                f"{r['id']} ({r['kind']}): {r['status']}" for r in miss)]
    return "\n".join(L) + "\n"
