# Investigation evaluation: `dev-deterministic`

> **Development cases.** This corpus shaped the rules and labels are derived, not adjudicated; results are exploratory.
> No model arm: only the deterministic assessor ran.

## Run

- created 2026-09-22T23:44:36+00:00; runner `vygl-rules.eval-investigation/1`; vygl-rules 0.5.0rc1; engine 1.25.0
- protocol `docs/eval/PROTOCOL.md` blob `26988d6e027b`; config blob `732a782e9b75`
- cases `dev-cve` (development), 86 assigned, 0 adjudicated, 19 projects; truth not_vulnerable 15, vulnerable 71; labels derived 86
- trees used: sparse 86; cases whose rule has a specification: 5
- provider: none; repeats 1; budget max_files=200, max_bytes=4000000, max_item_lines=120, max_output_tokens=16000, max_calls=0, timeout_s=600

## Primary outcome: correct investigations (adjudicated cases)

No case in this set is adjudicated for resolvability, so the primary outcome is not defined (PROTOCOL.md section 3). Secondary outcomes follow.

## Secondary outcomes (every assigned case)

| arm | completed | wrong dismissals [95% CI] | unsupported 'vulnerable' [95% CI] | no majority | operational |
|---|---|---|---|---|---|
| E | 86 / 86 | 0 / 71 0.0% [0.0, 5.1] | 0 / 15 0.0% [0.0, 20.4] | 0 | 0 |

### Verdicts by truth status

| arm | truth | vulnerable | not_vulnerable | not_applicable | unresolved | error | no-majority |
|---|---|---|---|---|---|---|---|
| E | vulnerable | 0 | 0 | 0 | 71 | 0 | 0 |
| E | not_vulnerable | 0 | 0 | 0 | 15 | 0 | 0 |

### Normalisation adjustments and errors

- E: none; errors: none

### Costs

| arm | calls | files read (mean) | bytes read (mean) | evidence items (mean) | input tok | output tok | latency ms (mean) | USD | USD / correct |
|---|---|---|---|---|---|---|---|---|---|
| E | 86 | 1.0 | 16,403 | 3.163 | 0 | 0 | - | - | - |

## Per-case outcomes

| case | arm | truth | expected | verdict | repeats |
|---|---|---|---|---|---|
| dev-0001 | E | vulnerable | - | unresolved | unresolved |
| dev-0002 | E | vulnerable | - | unresolved | unresolved |
| dev-0003 | E | not_vulnerable | - | unresolved | unresolved |
| dev-0004 | E | not_vulnerable | - | unresolved | unresolved |
| dev-0005 | E | vulnerable | - | unresolved | unresolved |
| dev-0006 | E | not_vulnerable | - | unresolved | unresolved |
| dev-0007 | E | vulnerable | - | unresolved | unresolved |
| dev-0008 | E | vulnerable | - | unresolved | unresolved |
| dev-0009 | E | vulnerable | - | unresolved | unresolved |
| dev-0010 | E | vulnerable | - | unresolved | unresolved |
| dev-0011 | E | vulnerable | - | unresolved | unresolved |
| dev-0012 | E | vulnerable | - | unresolved | unresolved |
| dev-0013 | E | vulnerable | - | unresolved | unresolved |
| dev-0014 | E | vulnerable | - | unresolved | unresolved |
| dev-0015 | E | vulnerable | - | unresolved | unresolved |
| dev-0016 | E | vulnerable | - | unresolved | unresolved |
| dev-0017 | E | vulnerable | - | unresolved | unresolved |
| dev-0018 | E | vulnerable | - | unresolved | unresolved |
| dev-0019 | E | not_vulnerable | - | unresolved | unresolved |
| dev-0020 | E | not_vulnerable | - | unresolved | unresolved |
| dev-0021 | E | not_vulnerable | - | unresolved | unresolved |
| dev-0022 | E | not_vulnerable | - | unresolved | unresolved |
| dev-0023 | E | not_vulnerable | - | unresolved | unresolved |
| dev-0024 | E | not_vulnerable | - | unresolved | unresolved |
| dev-0025 | E | not_vulnerable | - | unresolved | unresolved |
| dev-0026 | E | not_vulnerable | - | unresolved | unresolved |
| dev-0027 | E | vulnerable | - | unresolved | unresolved |
| dev-0028 | E | vulnerable | - | unresolved | unresolved |
| dev-0029 | E | vulnerable | - | unresolved | unresolved |
| dev-0030 | E | vulnerable | - | unresolved | unresolved |
| dev-0031 | E | not_vulnerable | - | unresolved | unresolved |
| dev-0032 | E | vulnerable | - | unresolved | unresolved |
| dev-0033 | E | vulnerable | - | unresolved | unresolved |
| dev-0034 | E | vulnerable | - | unresolved | unresolved |
| dev-0035 | E | vulnerable | - | unresolved | unresolved |
| dev-0036 | E | vulnerable | - | unresolved | unresolved |
| dev-0037 | E | vulnerable | - | unresolved | unresolved |
| dev-0038 | E | vulnerable | - | unresolved | unresolved |
| dev-0039 | E | vulnerable | - | unresolved | unresolved |
| dev-0040 | E | vulnerable | - | unresolved | unresolved |
| dev-0041 | E | vulnerable | - | unresolved | unresolved |
| dev-0042 | E | vulnerable | - | unresolved | unresolved |
| dev-0043 | E | vulnerable | - | unresolved | unresolved |
| dev-0044 | E | vulnerable | - | unresolved | unresolved |
| dev-0045 | E | vulnerable | - | unresolved | unresolved |
| dev-0046 | E | vulnerable | - | unresolved | unresolved |
| dev-0047 | E | vulnerable | - | unresolved | unresolved |
| dev-0048 | E | vulnerable | - | unresolved | unresolved |
| dev-0049 | E | vulnerable | - | unresolved | unresolved |
| dev-0050 | E | vulnerable | - | unresolved | unresolved |
| dev-0051 | E | vulnerable | - | unresolved | unresolved |
| dev-0052 | E | vulnerable | - | unresolved | unresolved |
| dev-0053 | E | vulnerable | - | unresolved | unresolved |
| dev-0054 | E | vulnerable | - | unresolved | unresolved |
| dev-0055 | E | vulnerable | - | unresolved | unresolved |
| dev-0056 | E | vulnerable | - | unresolved | unresolved |
| dev-0057 | E | vulnerable | - | unresolved | unresolved |
| dev-0058 | E | not_vulnerable | - | unresolved | unresolved |
| dev-0059 | E | vulnerable | - | unresolved | unresolved |
| dev-0060 | E | vulnerable | - | unresolved | unresolved |
| dev-0061 | E | vulnerable | - | unresolved | unresolved |
| dev-0062 | E | not_vulnerable | - | unresolved | unresolved |
| dev-0063 | E | vulnerable | - | unresolved | unresolved |
| dev-0064 | E | vulnerable | - | unresolved | unresolved |
| dev-0065 | E | vulnerable | - | unresolved | unresolved |
| dev-0066 | E | vulnerable | - | unresolved | unresolved |
| dev-0067 | E | vulnerable | - | unresolved | unresolved |
| dev-0068 | E | vulnerable | - | unresolved | unresolved |
| dev-0069 | E | vulnerable | - | unresolved | unresolved |
| dev-0070 | E | vulnerable | - | unresolved | unresolved |
| dev-0071 | E | vulnerable | - | unresolved | unresolved |
| dev-0072 | E | vulnerable | - | unresolved | unresolved |
| dev-0073 | E | vulnerable | - | unresolved | unresolved |
| dev-0074 | E | vulnerable | - | unresolved | unresolved |
| dev-0075 | E | vulnerable | - | unresolved | unresolved |
| dev-0076 | E | vulnerable | - | unresolved | unresolved |
| dev-0077 | E | vulnerable | - | unresolved | unresolved |
| dev-0078 | E | vulnerable | - | unresolved | unresolved |
| dev-0079 | E | vulnerable | - | unresolved | unresolved |
| dev-0080 | E | vulnerable | - | unresolved | unresolved |
| dev-0081 | E | vulnerable | - | unresolved | unresolved |
| dev-0082 | E | vulnerable | - | unresolved | unresolved |
| dev-0083 | E | vulnerable | - | unresolved | unresolved |
| dev-0084 | E | vulnerable | - | unresolved | unresolved |
| dev-0085 | E | vulnerable | - | unresolved | unresolved |
| dev-0086 | E | not_vulnerable | - | unresolved | unresolved |

Scoring: `vygl_rules/eval/investigation.py`; decision rules and margins: PROTOCOL.md section 6. A demonstration, development, or offline-provider run is never evidence that automatic suppression is safe.
