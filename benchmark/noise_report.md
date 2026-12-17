# vygl rule-noise report

Each rule ranked by how loudly it fires on real, **mostly-benign** open-source code (see `docs/NOISE.md`). On clean code, finding-volume is a false-positive proxy — this surfaces the *outlier* rules that would overwhelm the downstream verifier in production. Deterministic, LLM-free.

Engine: `semgrep` 1.165.0 (semgrep intrafile-taint default). Super-noisy gate: density ≥ per-lang P90 & ≥1.0/KLOC, breadth ≥ 2 repos, ≤80% single-file, ≥15 findings.

**Super-noisy: 0** · high-risk-profile: 1 · concentrated: 0 · localized: 6

## Per-language summary

| lang | repos | files | KLOC | findings | firing rules | super-noisy | high-risk | p90 dens | scan_err |
|------|------:|------:|-----:|---------:|-------------:|------------:|----------:|---------:|---------:|
| python | 4 | 1482 | 207.4 | 878 | 72 | 0 | 1 | 0.116 | 0 |
| java | 3 | 903 | 286.1 | 83 | 14 | 0 | 0 | 0.045 | 5 |
| javascript | 4 | 2912 | 312.5 | 1554 | 124 | 0 | 0 | 0.077 | 28 |
| go | 4 | 701 | 304.6 | 238 | 44 | 0 | 0 | 0.036 | 3 |
| php | 3 | 2416 | 322.8 | 183 | 31 | 0 | 0 | 0.028 | 0 |

## Super-noisy (ranked) — 0


## High-risk static profile (non-taint · LOW · no pattern-not · ERROR) — 1

- **[264] python `vygl.python.stdlib.hardcoded-secret`** — 5 findings, 0.024/KLOC, breadth=1 repos, top-file=20% · CWE-798
  - conf=LOW pattern ERROR no-pattern-not broad-regex → **tighten (add pattern-not / metavariable-pattern)**
  - top files: `vendor/noise/python/fastapi/docs_src/security/tutorial004_an_py310.py`×1, `vendor/noise/python/fastapi/docs_src/security/tutorial004_py310.py`×1, `vendor/noise/python/fastapi/docs_src/security/tutorial005_an_py310.py`×1

## Concentrated / Localized (single-file or single-repo — inspect, don't disable) — 6

- **[229] javascript `vygl.typescript.react.javascript-url-href`** — 40 findings, 0.128/KLOC, breadth=1 repos, top-file=5% · CWE-79
  - conf=MEDIUM pattern ERROR → **gate behind verifier or convert to taint**
  - top files: `vendor/noise/javascript/strapi/packages/core/admin/admin/src/components/MainNav/NavLink.tsx`×2, `vendor/noise/javascript/strapi/packages/core/admin/admin/src/components/DefaultDocument.tsx`×1, `vendor/noise/javascript/strapi/packages/core/admin/admin/src/components/FormInputs/Boolean.tsx`×1
- **[164] php `vygl.php.crypto.weak-hash`** — 17 findings, 0.053/KLOC, breadth=1 repos, top-file=11% · CWE-327/328
  - conf=MEDIUM pattern WARNING → **gate behind verifier**
  - top files: `vendor/noise/php/laravel-framework/src/Illuminate/Console/Scheduling/Event.php`×2, `vendor/noise/php/laravel-framework/src/Illuminate/Routing/Middleware/ThrottleRequests.php`×2, `vendor/noise/php/laravel-framework/src/Illuminate/Auth/Notifications/VerifyEmail.php`×1
- **[147] javascript `vygl.typescript.typeorm.querybuilder-orderby-injection`** — 33 findings, 0.106/KLOC, breadth=1 repos, top-file=33% · CWE-89
  - conf=MEDIUM taint ERROR → **gate behind verifier**
  - top files: `vendor/noise/javascript/strapi/packages/core/database/src/entity-manager/index.ts`×11, `vendor/noise/javascript/strapi/packages/core/core/src/migrations/database/5.0.0-discard-drafts.ts`×4, `vendor/noise/javascript/strapi/packages/core/data-transfer/src/strapi/queries/link.ts`×4
- **[142] javascript `vygl.javascript.pg-promise.raw-query-injection`** — 38 findings, 0.122/KLOC, breadth=1 repos, top-file=21% · CWE-89
  - conf=HIGH taint ERROR → **gate behind verifier**
  - top files: `vendor/noise/javascript/strapi/packages/core/core/src/services/document-service/repository.ts`×8, `vendor/noise/javascript/strapi/packages/core/content-manager/server/src/controllers/collection-types.ts`×4, `vendor/noise/javascript/strapi/packages/core/content-manager/server/src/controllers/relations.ts`×3
- **[121] javascript `vygl.typescript.typeorm.querybuilder-where-injection`** — 24 findings, 0.077/KLOC, breadth=1 repos, top-file=58% · CWE-89
  - conf=MEDIUM taint ERROR → **gate behind verifier**
  - top files: `vendor/noise/javascript/strapi/packages/core/database/src/entity-manager/index.ts`×14, `vendor/noise/javascript/strapi/packages/core/upload/server/src/controllers/admin-folder-file.ts`×4, `vendor/noise/javascript/strapi/packages/core/upload/server/src/services/folder.ts`×4
- **[112] python `vygl.python.sql.hardcoded-sql-expression`** — 24 findings, 0.116/KLOC, breadth=1 repos, top-file=45% · CWE-89
  - conf=HIGH taint WARNING → **gate behind verifier**
  - top files: `vendor/noise/python/django/django/core/cache/backends/db.py`×11, `vendor/noise/python/django/django/db/backends/sqlite3/schema.py`×2, `vendor/noise/python/django/django/contrib/gis/db/backends/postgis/operations.py`×1
