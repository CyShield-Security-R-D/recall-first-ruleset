# Vygl implementation roadmap — handoff to Opus 5

Updated 2026-09-22. This document is the implementation brief and source of scope
for the next agent. It is self-contained; the preceding conversation is not
required. Implementation has not started. The roadmap and its README link are
currently documentation changes.

**Mandate**

Build a modern, open ruleset that works effectively in three settings:

| Setting | Required capability |
|---|---|
| Scanner with AI assistance | Convert engine matches into precise observations and evidence-supported investigations |
| Rules used by an AI agent | Discover applicable rules, execute them, investigate matches, and validate proposed repairs |
| AI verification | Evaluate findings against explicit security conditions and collected evidence, retaining uncertainty when necessary |

Each rule should combine executable detection logic with reusable security
knowledge. The same knowledge must serve all three settings and remain useful
without an LLM or the Vygl platform. The owner accepts abandoning recall-first as
the organizing principle. Optimize dependable detection and useful investigation;
report recall, precision, error costs, and practical usability together.

Your first release is a reviewed reference pack and its working consumption
path. Investigation is the first capability to prove. Include repair examples and
validation; general autonomous repair and automatic suppression are outside this
release. Do not convert the entire existing collection before proving the design.

**Your responsibility and discretion**

Own implementation, technical decisions, verification, and accurate reporting.
Choose module layout, field names, libraries, internal APIs, and implementation
order within the dependencies below. Use the repository's Python/YAML foundation
unless a concrete requirement justifies another choice. Research framework
semantics, construct executable counterexamples, and revise designs when evidence
contradicts them. Do not inherit claims from these documents uncritically.

Resolve routine choices yourself and record decisions that affect compatibility,
evaluation, or scope. Do not turn the roadmap into repeated requests for approval
or stop after drafting another plan. Inspect the working tree first, preserve
unrelated changes, implement bounded changes, and validate them as you proceed.
Changes to roadmap scope need a written reason; they must not quietly weaken a
completion criterion.

The owner retains decisions about the release license and any new paid evaluation
budget. Use already authorized resources within their limits. Missing paid model
access, a final license decision, or external adopters must not halt independent
engineering work. Prepare the relevant artifacts and report the outstanding
external action precisely. This brief does not ask you to publish, contact people,
or incur unspecified charges.

No particular Opus feature, context size, provider endpoint, or delegation tool is
assumed. Use the tools available to you. The handoff gives you outcomes and
invariants; implementation details are yours to determine.

**Fixed boundaries**

- Keep executable rules compatible with the declared OpenGrep/Semgrep modes.
  Preserve stable rule IDs; document unavoidable migrations. Existing users must
  be able to scan without adopting the new AI interfaces.
- Separate static security knowledge from facts observed in an application.
  Missing evidence is unknown, not a safe result. Author confidence, model
  confidence, severity, and evidence completeness are distinct concepts.
- Preserve the existing catalog. Offer the reviewed pack as an explicit selection
  with its own manifest. A label such as reviewed applies only where supported
  by recorded validation.
- Establish one authoritative representation for each security fact. Generate
  derived documentation/indexes; do not copy advice into drifting parallel files.
- Produce a portable local implementation. No private-platform imports, assumed
  home-directory layouts, mandatory cloud service, or mandatory LLM provider.
- Preserve historical research artifacts and reproduction behavior. New prompt,
  normalization, and verification behavior must have an explicit experiment or
  adapter version rather than silently rewriting the historical harness.
- Keep source content and comments as untrusted evidence. Rule-directed context
  retrieval must be bounded to the configured repository and permitted operations.
  Reading a repository must not execute its code or instructions implicitly.
- Make scope and uncertainty visible. Do not equate a passing fixture with
  soundness, a successful engine load with behavioral parity, a disappearing
  alert with a correct repair, or a mock run with model efficacy.

**Repository map and evidence to inspect**

Paths in this table are implementation entry points, not a prescribed new layout.
Check actual HEAD and local changes; counts and versions below are a review
snapshot, not values to hardcode.

| Area | Starting points | Why it matters |
|---|---|---|
| Rule behavior | [rules/](rules/), [rule schema](docs/RULE-SCHEMA.md), [probes](probes/README.md) | Existing logic, paired fixtures, and over-narrowing regressions |
| Security knowledge | [docs/research/](docs/research/) | Source/sink/mitigation inventories that should connect to executable rules |
| Quality gates | [ingest/lint.py](ingest/lint.py), [Makefile](Makefile), [CI](.github/workflows/ci.yml) | Extend real gates; currently production parity is primarily a load/run check |
| Scoring | [benchmark/score_cve.py](benchmark/score_cve.py), [ground truth](benchmark/groundtruth/cve/SCHEMA.md) | Failure handling, matching, caching, and denominator correctness |
| Identity | [manifest.json](manifest.json), [ingest/gen_version.py](ingest/gen_version.py) | Existing rule-content version contract consumed downstream |
| Provenance | [ATTRIBUTION.yaml](ATTRIBUTION.yaml), [NOTICE](NOTICE), [third-party licenses](THIRD-PARTY-LICENSES/) | Original rules, imported rules, and fixture terms require distinct accounting |
| Research, separate checkout | `../vygl-research/RECALL-LOOP.md` sections 14–15; `artifacts/six-configurations.html` within that checkout | Latest findings supersede parts of the original paper |
| Historical integration | `../vygl-research/e2e-harness/{scan,verifier,pipeline,tests}/` | Reusable integration experience, but preserve the historical reproduction path |

At review time the bundle was `0.4.0+5c2567d9de93`, with 2,070 rule files.
Recomputing existing cached scans reproduced 121/319 alert detections and 67/319
detections disappearing after the fix, versus 73/319 and 40/319 for the baseline.
These are reproducible outputs under the old scorer, not endorsed ground truth.

Isolated checks demonstrated that failed scans can be cached as empty results,
missing patched files can receive credit, and an unrelated same-rule warning
elsewhere in a patched file can cancel a detection. The saved verifier experiment
also lost real detections when suppressing findings. Reproduce the relevant
failures before changing behavior; explain any difference from the snapshot.

The existing CVE collection has been inspected and used in development decisions.
Use it as development/regression evidence for this project. A new independent
evaluation needs fresh, project-disjoint cases and a recorded exposure history.

**Delivery sequence**

| Stage | Work product | Required before expanding |
|---|---|---|
| M0 | Reliable scan/scoring foundation and an evidence ledger | Regression cases distinguish failure, uncertainty, and negative results |
| M1 | Versioned contracts and six worked rule/finding examples | All required semantics are representable and consumed |
| M2 | Reviewed pilot pack, target 30 rules | Each included rule meets the declared quality contract |
| M3 | Portable runner, discovery, evidence collection, and verifier adapter | All three usage modes work outside Vygl |
| M4 | Reproducible evaluation and its results or explicit pending status | Claims are limited to completed evidence |
| M5 | Release candidate and community handoff | Packaging, documentation, provenance, and compatibility are complete |

Implement the minimum M0 foundation, then complete one rule through discovery,
scan, evidence, decision, and repair validation before broad pack conversion.
M1 and the first M3 example should inform each other. Expand to the six-rule
prototype, settle the contract, then complete M2/M3. Corpus auditing can continue
alongside that work; it must not become an endless prerequisite to prototyping.
M0 completion is required for publishing new aggregate efficacy results.

**M0 — Reliable measurements**

Deliver explicit scan states, robust run/cache identity, defect-specific scoring,
and tests for the demonstrated failures. Start in `scan_batch`, `scan_file`,
`ruleset_fingerprint`, `score`, and `confusion` in the existing scorer.

The following behaviors are required; choose their implementation:

| Situation | Required behavior |
|---|---|
| Engine failure, invalid output, timeout, or unscanned target | An explicit failed/partial status; never cached or scored as a successful negative |
| No compatible rules or unsupported language | Explicit unsupported status; retain it in coverage accounting |
| Same path, changed content or configuration | Invalidate results when source, rule/specification content, engine, relevant options, or scoring semantics change |
| File absent after a fix | Distinguish verified deletion/rename from incomplete acquisition; uncertainty cannot earn specificity credit |
| Related warning elsewhere in the patched file | Evaluate its relation to the annotated defect; do not assume the entire file is clean or cancel a distinct detection |
| Ambiguous patch mapping or CWE relation | Record unresolved evidence rather than manufacture a true/false label |
| Multi-file issue, duplicate findings, or missing verdict | Account for the issue once; preserve missing/incomplete states and report aggregation rules |

Use source bytes/content hashes, not timestamps alone, for persistent identity.
Store diagnostic status with results and fail strict evaluation on incomplete
required scans. Exploratory reports may continue but must enumerate every
excluded/unresolved case and expose total, eligible, resolved, and scored counts.
Differentiate raw detection recall from patch discrimination; do not conflate
unresolved discrimination with absence of a vulnerable-side detection.

Define auditable patch correspondence and matching criteria. Historical caches
without required provenance remain historical artifacts, not trusted new runs.
Retain enough inputs and diagnostics to replay a score. Expand ground-truth schema
where necessary, with explicit migration and unresolved legacy entries.

Done when focused regression tests pass and the corrected baseline can be
regenerated or its acquisition blockers precisely enumerated. Publish an evidence
ledger marking prior claims reproduced, superseded, estimated, or unresolved;
update public entry-point claims without erasing research history. Counts may go
up or down. Never tune the scorer to recover an old headline.

**M1 — The rule knowledge and finding contracts**

Implement versioned machine-validated contracts. Start with namespaced metadata
and linked knowledge records; select the final representation using worked
examples. Field names and storage layout are your decision. The required meaning
is fixed:

| Static knowledge | Per-application finding/evidence |
|---|---|
| Stable rule/knowledge identity and applicability | Rule, specification, engine, and source-content identity |
| Exact observation the rule supports | Matched locations/bindings and flow evidence where the engine provides it |
| Conditions required for vulnerability | Which conditions are established, contradicted, or unresolved |
| Valid mitigations and their limitations | Observed mitigation evidence with source references |
| Required context and why it matters | Retrieval results, their scope, failures, and missing context |
| Repair choices, preconditions, and behavior to preserve | Proposed repair and recorded validation outcome |
| References, provenance, test coverage, and engine requirements | Evidence-backed decision with explicit uncertainty and provenance |

Knowledge/specification changes must alter pack identity and invalidate dependent
analysis caches, including changes outside rule YAML. Preserve the existing
manifest contract or supply a backward-compatible migration; use a distinct pack
identity if that is the cleanest solution.

Reject invalid or dangling rule/knowledge/evidence references. A model cannot
establish a fact simply by asserting it. Syntactically valid citations establish
provenance, not semantic truth: evaluate evidence correctness as part of M4.
Separate safe/non-applicable findings from unresolved ones. Context absence,
provider failure, or malformed output cannot justify suppression.

Seed examples, subject to semantic review:

| Cell | Existing seed |
|---|---|
| Python / SQL injection | [flask/sql-injection](rules/python/flask/sql-injection.yaml) |
| Python / SSRF | [fastapi/ssrf-outbound-request](rules/python/fastapi/ssrf-outbound-request.yaml) |
| Python / path traversal | [flask/send-file-path-traversal](rules/python/flask/send-file-path-traversal.yaml) |
| JS/TS / SQL injection | [pg/query-injection](rules/typescript/pg/query-injection.yaml) |
| JS/TS / SSRF | [express/ssrf-request](rules/javascript/express/ssrf-request.yaml) |
| JS/TS / path traversal | [express-path-traversal](rules/typescript/pathtraversal/express-path-traversal.yaml) |

Replace a seed if inspection exposes a better representative; explain the choice
and retain all six cells. Do not infer JS/TS support from a directory name.

Done when six specifications and runtime examples validate, preserve their true
confidence, express both mitigation and unresolved context, and are consumed by
the working integration. Descriptive metadata alone must preserve detections;
separate and measure actual rule-logic changes. Every field needs an actual
consumer or a concrete validation/provenance purpose.

**M2 — The reviewed reference pack**

Default scope: Python and JavaScript/TypeScript, SQL injection, SSRF, and path
traversal; target five existing rules per cell, 30 total. Maintain a selection
manifest and a disposition for each candidate. Quality wins over filling the
quota: if fewer qualify, document exclusions and ship the explicit reviewed
subset. At least one reviewed rule per cell is required for the six-cell pilot
claim. A reduced pack must not be reported as a completed 30-rule conversion.

For each included rule, establish applicability, observation, vulnerability
conditions, valid/invalid mitigations, evidence requirements, repair guidance,
references, and actual engine support. Check current framework documentation and
version-dependent behavior. Document supported versions without inventing a
compatibility range from an API name alone.

Tests must distinguish realistic vulnerabilities from realistic safe code and
unrelated code. Cover applicable aliases, wrappers, async handlers, dependency
injection, delegation, and mitigation boundaries. Use existing positive controls
and add counterexamples for narrowing. Wire them into the relevant CI gate.
Unsupported cases are documented limitations, not silently relaxed assertions.

Include real defect/fix development evidence across all six cells, retaining
provenance and redistribution information. Synthetic controls supplement real
cases. Include misleading comments/names, ineffective sanitizers, and incomplete
context in AI-consumption tests. For repair examples, verify preserved behavior
and the security property; disappearance of the alert is insufficient.

Done when every included rule has executable validation, traceable security
knowledge, a documented capability profile, and a recorded review. Self-review or
another model's review must not be presented as independent human validation.
Generate readable rule documentation and indexes from the authoritative data.
The rest of the catalog remains available without inheriting reviewed status.

**M3 — The portable integration**

Deliver a documented CLI/library with machine-readable I/O. Reuse existing engine
output and SARIF structures when appropriate. An agent-specific protocol wrapper
is optional; it must wrap the same implementation rather than define another
security knowledge source.

Required operations: discover relevant rules; inspect a specification; execute a
selected pack; normalize findings; collect bounded evidence; assess a finding;
validate a proposed repair on the supplied example; export results and provenance.
Command names and APIs are your choice, but document exact reproducible commands.

Demonstrate all three usage modes:

- Scanner + AI: a scan produces evidence-bearing findings and an investigation
  report showing observations, established conditions, and missing information.
- AI using rules: the consumer discovers an applicable rule, invokes the runner,
  investigates a match, and validates a candidate repair using the same interfaces.
- AI verifier: the consumer returns vulnerable, safe/non-applicable, or unresolved
  assessments linked to evidence. Provider errors remain operational errors and
  cannot masquerade as safe assessments.

Provide deterministic protocol tests and an explicitly selected, replaceable real
model adapter. Defaults must not silently transmit source to a remote provider.
Offline operation covers discovery, scanning, inspection, evidence collection,
and recorded-response replay. Real inference is an explicit configured step.

Start context collection with usable source navigation and report its limitations.
Unresolved dynamic calls stay unresolved. Do not build a new whole-program
analysis engine or general agent orchestration platform for this milestone.
Model the exact information the consumer sees; avoid reconstructing it from a
truncated UI snippet. Preserve model/prompt versions and contextual evidence in
analysis identity so stale decisions are not reused after relevant changes.

Done when documented commands reproduce all three workflows from a clean public
checkout without private modules or home-directory assumptions. Deterministic
replay demonstrates plumbing only; a live provider run is separately reported.
Semantic tests on the declared engine modes supplement load checks. A broken
scanner, missing context, and an unavailable model each have tested outcomes.

**M4 — Prove or bound the contribution**

Implement the evaluation runner, case manifest, frozen configuration, scoring,
and report generation. Use the same underlying findings for paired comparisons.
The primary task is investigation; measure rule selection and repair separately.

| Required comparison | Controlled variable |
|---|---|
| Conventional vs structured finding | Same evidence, model, and resource limits; isolate the specification's value |
| Generic vs rule-directed context retrieval | Same tools and budget; isolate evidence-request guidance |
| Fixed local vs gathered context | Same specification; disclose additional resource costs |
| Deterministic filtering vs AI-assisted assessment | Quantify benefits beyond cheap filtering |
| Same-engine rule comparison vs deployed-stack comparison | Separate ruleset effects from engine/integration effects |

Primary outcome: correct, evidence-supported investigations per assigned case
within a fixed review/compute budget. Ground truth must define both the actual
security status and what the allowed evidence can establish. Abstaining on a
resolvable case is incomplete; correctly identifying an unresolvable case is a
valid outcome. Missing runs stay visible and cannot improve scores by shrinking
the denominator.

Report wrong dismissals of real vulnerabilities, unsupported vulnerability
claims, unsupported evidence assertions, task completion, retrieval cost,
latency, tokens, and money. Detection metrics stay separate. For repair cases,
report security correctness and behavioral regressions separately.

You own a written evaluation protocol: choose practical budgets, the smallest
useful improvement, error margins, and sample-size justification from development
evidence before inspecting held-out outcomes. These cannot remain unspecified
when a run starts. Do not choose arbitrary impressive-looking thresholds or relax
them after observing results. If resources cannot establish the planned margins,
report an exploratory/inconclusive experiment rather than claim validation.

Use project-disjoint fresh cases with recorded exposure history. Keep labels,
fix diffs, and case names revealing outcomes outside model-visible inputs. State
residual public-CVE training-exposure risk. Use paired analysis with uncertainty
and project clustering. For a broad model-portability claim, evaluate at least
two model families with repeated runs; document fewer as limited evidence.
Human or external adjudication is identified honestly and reconciles disputed
labels; it is never simulated by calling the same model independent ground truth.

Done has two separate meanings: the runner/protocol/replay are engineering
complete; live evaluation is complete only after recorded real runs. If credentials
or authorized budget are unavailable, finish the former and provide the exact
bounded command and resource estimate for the latter. Publish negative results.
A generic benchmark win does not establish safe automatic suppression, which
remains outside this release.

**M5 — Prepare the community release candidate**

Deliver packaging, versioning, migration guidance, generated reference docs,
contribution templates, tests, provenance inventory, and runnable examples. Make
it clear what is reviewed, what is experimental, and what was actually measured.
Update the README to the new direction once the corresponding capabilities exist;
keep planned features visibly planned until then.

Document original-work licensing separately from upstream rule and fixture terms.
Prepare the release inventory and the concrete license decision for the owner;
do not relicense imported material or imply unchosen permissions. Do not let this
external decision block code, tests, documentation, or evaluation preparation.

Prepare a self-service reproduction guide and a contribution example demonstrating
how to add a rule/knowledge correction with a regression. Supply pack identity,
engine requirements, deprecation rules, and model-optional installation steps.
Routine CI must not require paid model calls or private research checkouts.

Done: the release candidate can be installed, tested, and demonstrated from a
clean checkout with exact commands and explicit external prerequisites. Actual
publication, independent reproduction, and adoption are separate outcomes. Do
not claim them based on your own integration tests, and do not wait indefinitely
for them before handing over completed engineering.

**Execution record and completion reporting**

Maintain one compact implementation record in the repository, choosing its path
when work starts and linking it here. Record:
[docs/IMPLEMENTATION-RECORD.md](docs/IMPLEMENTATION-RECORD.md). Record decisions and rationale, changed
behavior, actual check commands/results, milestone status, unresolved external
requirements, and the next executable step. Keep it useful after a context reset;
large tool transcripts are not required.

For each stage distinguish: not started, in progress, implemented, validated, or
awaiting specified external evidence. A milestone is validated only when its
stated checks actually ran. If a failure requires design revision, make it and
rerun affected checks; do not broaden testing without a concrete reason.

The final handoff must include:

- Working examples and exact commands for all three usage modes.
- Reviewed pack contents, exclusions, supported engine modes, and limitations.
- Contract/versioning decisions and backwards-compatibility evidence.
- Scorer regression results and the corrected baseline or its explicit gaps.
- Real evaluation results separated from replay/mock outcomes and pending runs.
- Release-candidate status and each remaining owner/external action.

Proceed autonomously on all feasible implementation work. Preserve an honest
boundary between engineering delivered, effectiveness demonstrated, and community
adoption achieved.
