# TypeScript / Node.js SAST Detection Knowledge Base (DKB)

**Scope:** TypeScript (and the JavaScript it compiles to) source taint-analysis rules for
the vygl-rules project. Covers both the **server** (Node.js / Bun / Deno + Express,
Fastify, NestJS, Koa, Hapi, Next.js API routes) and the **browser** (React, Angular,
Vue, Svelte, SolidJS + plain DOM) execution contexts.

**Priority:** RECALL. The sink inventory must be exhaustive enough that detection rules
miss no variant/overload/alias/wrapper. Precision is recovered with the `sanitizers`
and `fp_traps` lists, not by shrinking sink coverage.

This document is the human-readable companion to `typescript.yaml` (machine-readable,
consumed by rule work). Where the two disagree, `typescript.yaml` is authoritative for
the literal sink/source strings.

## How to read this

For each vulnerability class:
- **Sinks** — the dangerous call/assignment that, given tainted input, realises the bug.
  Each is tagged `[server]` or `[browser]` (or both) because the I/O sink surface differs
  sharply between contexts (`child_process`/`fs` never exist in the browser; `document.*`
  never exists server-side). `x = TAINT` denotes an **assignment sink** — the property is
  the sink, not a function call.
- **Sources** — untrusted entry points. The Node web source set is shared across classes
  (`req.query/params/body/headers/cookies`, NestJS param decorators, Fastify/Koa/Hapi
  equivalents, GraphQL/tRPC/WebSocket payloads), so it is repeated per class for
  self-contained rule authoring. Browser sources are the DOM-XSS source set
  (`location.*`, `document.referrer`, `postMessage`, `localStorage`, `window.name`).
- **Sanitizers** — calls/patterns that neutralise taint and should cut a finding.
- **FP traps** — patterns that *look* like the sink but are safe; encode these as
  `pattern-not` / `pattern-not-inside` / `pattern-sanitizers`.

**Author rules per context.** A single rule mixing `innerHTML` and `child_process.exec`
will generate cross-context FPs. Prefer `mode: taint` (sources + sinks + sanitizers);
reserve single-pattern rules for "dangerous API present" checks (e.g. `node-serialize`,
`vm.runInNewContext`, `bypassSecurityTrust*`, `js-yaml` legacy `load`).

**The tagged-template nuance (TypeScript-specific, recall- AND precision-critical).**
Modern Node DB/shell libraries expose *two* shapes:
- A **tagged-template** form that auto-parameterizes/auto-quotes — SAFE:
  `prisma.$queryRaw\`...${x}\``, `sql\`...${x}\`` (postgres/Drizzle/Kysely),
  zx/execa `$\`...${x}\``.
- An **`*Unsafe` / `.raw` / `.unsafe` / `.literal`** escape hatch that takes a plain
  string — the actual SINK: `$queryRawUnsafe`, `sql.raw`, `sql.unsafe`,
  `Sequelize.literal`, `Prisma.raw`.

Detect the escape-hatch variants and string concatenation into them; do NOT flag the
tagged-template form. This single distinction is the largest source of both missed bugs
and false positives in Node SAST.

---

## CWE-89 — SQL Injection (A03:2021 Injection)

**Coverage themes (recall-critical):**
- **Low-level drivers** — the sink is a concatenated SQL string passed to
  `query`/`execute`: `mysql`/`mysql2` `connection.query/execute`, `pg`
  `client.query(text)` (string *or* `{ text }` config form), `pg-promise`
  `db.any/one/many/none` and the raw `^`/`~` format modifiers, `postgres` (porsager)
  `sql.unsafe(...)`, `sqlite3` / `better-sqlite3` `run/get/all/exec`, `mssql`
  `request.query/batch`, `oracledb` `connection.execute`, `cassandra-driver`
  `client.execute` (CQL injection).
- **mysql2 `.execute` is NOT automatically safe** — it prepares the *string you give it*.
  If that string was built by concatenation, the `?` placeholders are gone and it is
  injectable. Detect concatenation into the SQL argument, not the presence of `execute`.
- **Knex** — query-builder methods are safe; the escape hatches are the sinks:
  `knex.raw`, `whereRaw`/`havingRaw`/`orderByRaw`/`groupByRaw`/`joinRaw`/`fromRaw`,
  `schema.raw`.
- **Sequelize** — `sequelize.query(<concat>)` without `{ replacements }`/`{ bind }`,
  plus `Sequelize.literal(...)` (and tainted `order`/`group` identifiers).
- **TypeORM** — `query`/`queryRunner.query`/`dataSource.query`/`manager.query` with a
  concatenated string; `QueryBuilder.where/andWhere/orderBy` built by concatenation
  instead of `:param` binding.
- **Prisma** — `$queryRawUnsafe` / `$executeRawUnsafe`, and `Prisma.raw(...)` /
  `Prisma.sql` used as an interpolation inside `$queryRaw`.
- **Drizzle / Kysely / MikroORM / Objection** — `sql.raw(...)`, `em.execute(...)`,
  `.whereRaw`, raw escape hatches.
- **NoSQL (folded into the injection family, see also CWE-943):** passing
  `req.body`/`req.query` *objects* straight into `collection.find(...)` enables operator
  injection (`$ne`, `$gt`, `$regex`, `$where`); `$where`/`$expr`/`$function`/`mapReduce`
  with tainted JS strings.

**Sanitizers:** parameterized queries (`mysql2.execute(sql, [params])`, `pg` `$1` +
values array); tagged-template SQL builders **used as templates**; Knex builder methods
with bound values; Sequelize `{ replacements }`/`{ bind }` over **constant** SQL; TypeORM
`:param` binding; ORM standard CRUD (`findOne`/`save`); allowlist for un-parameterizable
identifiers (table/column/`ORDER BY` direction); `express-mongo-sanitize` + scalar
coercion for NoSQL.

**FP traps:** tagged-template `sql\`\`` / `$queryRaw\`\``; fully constant SQL; `mysql2`
`.execute` with constant SQL + params array; Knex chains without `*Raw`; TS interface
fields named `query`.

---

## CWE-79 — Cross-Site Scripting (A03:2021 Injection)

Two sub-families: **DOM/client XSS** (browser write sinks) and **server/reflected XSS**
(response body + template engines).

**Raw DOM write sinks [browser]:** `innerHTML =`, `outerHTML =`, `insertAdjacentHTML`,
`document.write`/`writeln`, `Range.createContextualFragment`,
`DOMParser.parseFromString(..., 'text/html')`, legacy `el.setHTML`; URL/attribute sinks
`el.src`/`el.href`/`iframe.srcdoc =`, `setAttribute('src'|'href'|'srcdoc'|'on*', ...)`
(`javascript:`/`data:` schemes); `style.cssText`/inline event handler assignment.

**DOM code-exec sinks [browser]** (overlap with CWE-94/95): `eval`, `new Function`,
`setTimeout`/`setInterval` with a **string** argument, `location`/`location.href`/
`assign`/`replace`/`window.open` with a `javascript:` URL; jQuery `$()`/`.html()`/
`.append`/`.before`/`.after`/`.replaceWith`/`.parseHTML`/`$.globalEval`.

**Framework escape hatches [browser]:**
- **React:** `dangerouslySetInnerHTML={{ __html }}`, `ref.current.innerHTML =`,
  `<a href={javascript:...}>`.
- **Angular:** `DomSanitizer.bypassSecurityTrustHtml/Script/Style/Url/ResourceUrl`,
  `[innerHTML]` bound to a bypassed value, `Renderer2.setProperty(el,'innerHTML',...)`,
  direct `nativeElement.innerHTML =` (escapes Angular's auto-sanitizer).
- **Vue:** `v-html`, render-function `domProps.innerHTML`.
- **Svelte:** `{@html ...}`. **SolidJS:** `innerHTML={...}`. **lit:** `unsafeHTML(...)`.
- **Trusted Types:** a policy `createHTML`/`createScriptURL` that returns input unsanitized.

**Server/reflected sinks [server]:** `res.send/write/end(TAINT)` with HTML content-type;
template engines' **unescaped** interpolation — EJS `<%- %>`, Handlebars `{{{ }}}` /
`SafeString`, Pug `!=` / `!{}`, Mustache `{{{ }}}` / `{{& }}`, Nunjucks `| safe` /
autoescape off; SSR `renderToString` with `dangerouslySetInnerHTML`.

**Sources [browser]:** `location.*` (href/search/hash/pathname), `document.URL`/
`documentURI`/`baseURI`, `document.referrer`, `window.name`, `URLSearchParams`,
`document.cookie`, `localStorage`/`sessionStorage`, `postMessage` `event.data`,
WebSocket `onmessage`, `history.state`. **Sources [server]:** the full Node request set.

**Sanitizers:** `DOMPurify.sanitize` (no unsafe `ALLOW_*` relaxations); `textContent`/
`innerText`/`createTextNode`; framework **default** escaping (JSX `{}`, Angular/Vue/Svelte
interpolation) left intact; enforced Trusted Types; `sanitize-html` (server); HTML
encoders `he.encode`/`escape-html`/`lodash.escape` (HTML-body context only); escaped
template interpolation (EJS `<%= %>`, Handlebars `{{ }}`, Nunjucks autoescape on); URL
scheme allowlist before `href`/`src`.

**FP traps:** `textContent`/`setAttribute('class'|'id',...)` misread as `innerHTML`;
default-escaped framework interpolation; `dangerouslySetInnerHTML` fed a constant or a
DOMPurify-sanitized value; escaped `<%= %>`/`{{ }}` confused with raw variants;
`setTimeout` with a function reference (not a string).

---

## CWE-78 — OS Command Injection (A03:2021 Injection)

**`node:child_process` — shell-interpreting variants are highest risk:**
- `exec(TAINT)` / `execSync(TAINT)` — spawn a shell and interpret `; | & $() \`` etc.
- `spawn`/`spawnSync` with `{ shell: true }` and tainted cmd/args.
- `execFile`/`execFileSync` where the **file** is tainted, or `{ shell: true }` is set.
- `fork(modulePath)` with tainted module path; `util.promisify(exec)(TAINT)`.

**Library wrappers:** `shelljs.exec`, `execa(..., { shell: true })` / `execaCommand` /
`$\`...\`` raw, `cross-spawn` with shell, `node-cmd run/get`, Google `zx` `$\`\`` (raw),
`sudo-prompt.exec`, `open(TAINT)`, `ssh2 exec` (remote).

**Code-as-command (CWE-94/95 overlap, folded for recall):** `eval`, `new Function`,
`vm.runInNewContext`/`runInThisContext`/`Script.runInContext`, `require(TAINT)` with
attacker-controlled specifier, `module._compile`.

**Two injection mechanics:**
1. **Shell interpretation** — `exec`/`execSync` and any `{ shell: true }` form pass the
   string through `/bin/sh -c`, so metacharacters inject commands.
2. **Argument injection** — even `execFile`/`spawn` (no shell) are vulnerable if the
   *binary path* is tainted, or if a tainted arg is interpreted by the target program
   (e.g. leading `--option`, or `git`/`tar` flags). Cover both.

**Sanitizers:** `execFile`/`spawn` with `shell:false` (default) + a fixed binary + an
**argument array**; strict allowlist of commands; positive `/^[A-Za-z0-9_.-]+$/` arg
validation; least-privilege. `shell-quote` only as defense-in-depth.

**FP traps:** `spawn`/`execFile` with default `shell:false` + arg array; constant command
string; `zx`/`execa` `$\`\`` where interpolations are auto-quoted (sink only on `.raw` or
string concat); `require()` with a static literal.

---

## CWE-22 — Path Traversal (A01:2021 Broken Access Control)

**`node:fs` — read, write, and metadata calls all matter** (sync + `fs.promises`
variants): `readFile`/`writeFile`/`appendFile`/`open`/`createReadStream`/
`createWriteStream`/`readdir`/`opendir`/`stat`/`lstat`/`access`/`unlink`/`rm`/`rmdir`
(arbitrary delete)/`rename`/`copyFile`/`cp`/`mkdir`/`realpath`/`readlink`/`symlink`/
`link`/`truncate`/`chmod`/`chown`/`utimes` — all with a tainted path.

**File-serving:** Express `res.sendFile`/`res.download` (needs `{ root }` + `dotfiles`
guard), `express.static`/`serve-static` with user-derived path, `@fastify/static`
`reply.sendFile`, `koa-send`.

**Path construction & module load:** `path.join(base, TAINT)` / `path.resolve(base,
TAINT)` feeding an `fs` sink (`../` escapes base); `require(TAINT)` / dynamic
`import(TAINT)` (also code exec); `glob`/`fast-glob`/`globby` pattern from input.

**Zip Slip:** archive extraction where entry paths come from the archive —
`tar.x`/`tar.extract`, `adm-zip.extractAllTo`, `unzipper`, `decompress`; also
`multer`/`formidable` destination/filename callbacks using tainted `originalname`.

**Sanitizers:** `path.basename` to strip directories; **resolve-then-contain** (`const p
= path.resolve(BASE, t); if (!p.startsWith(BASE + path.sep)) reject`); filename/id
allowlist; reject `..`, NUL byte, absolute paths; `res.sendFile` with `{ root }` +
`dotfiles:'deny'` + containment check; `decodeURIComponent` **before** validating
(defeat `%2e%2e`).

**FP traps:** `path.join` of constant literals; `sendFile`/`static` of a fixed asset;
`path.basename`-sanitized input; a present `startsWith(root)` containment check.

---

## CWE-918 — Server-Side Request Forgery (A10:2021 SSRF)

**Node core:** `http.request`/`http.get`, `https.request`/`https.get`, global `fetch`
(Node 18+/undici), `undici.request`/`fetch`/`Client`/`Pool`, raw `net.connect`/
`tls.connect`, `dgram.send`.

**HTTP client libraries:** `axios(url)` / `axios.get/post/request({ url })` and
`axios.create()` instances, `node-fetch`, `got`/`got.get({ url|prefixUrl })`, legacy
`request`/`request-promise`, `superagent`, `needle`, `ky`, `http-proxy` /
`http-proxy-middleware` target (proxy SSRF), and any client **following redirects** to
internal hosts (`follow-redirects`).

**Higher-level fetchers** that wrap HTTP and are easy to miss: `puppeteer page.goto`,
image fetch→`sharp`, link-preview/OEmbed/`metascraper`, `rss-parser parseURL`, webhook
senders, cloud SDKs fetching a user URL.

**Sanitizers:** host/domain allowlist (post-DNS); `new URL()` + validate
protocol/host/port separately; block private/loopback/link-local/**metadata
`169.254.169.254`** ranges *after* DNS resolution; `ssrf-req-filter`/`got-ssrf` agents on
**both** `httpAgent`+`httpsAgent`; disable/cap redirects and re-validate each hop; never
derive axios `socketPath` from input.

**FP traps:** constant/config URL; URL validated against allowlist before the call; fixed
`baseURL`/`prefixUrl` with only a constant path appended.

---

## CWE-502 — Insecure Deserialization (A08:2021)

**JS object deserialization that executes or pollutes:** `node-serialize.unserialize`
(classic RCE via `_$$ND_FUNC$$_` IIFE), `funcster`/`serialize-to-js.deserialize`,
`eval('(' + TAINT + ')')`/`new Function` over a serialized blob.

**YAML:** `js-yaml` legacy `load(TAINT)` (pre-v4 default loads custom types) / `loadAll`
with `FULL_SCHEMA`/`DEFAULT_FULL_SCHEMA`; `yaml` (eemeli) `parse` with custom tags.

**Other formats:** XML deserializers building typed objects (`xml2js` with prototype
keys → pollution); `JSON.parse(TAINT, reviver)` whose reviver instantiates classes, or
result merged into a prototype (pollution gadget); `msgpack`/`cbor`/`bson` decode feeding
polymorphic constructors; `v8.deserialize` of untrusted buffers; `flatted`/`circular-json`.

**Sanitizers:** `JSON.parse` with **no reviver**, result treated as plain data;
`js-yaml` v4 `load` (safe schema now default) / explicit `safeLoad` / `{ schema:
JSON_SCHEMA }`; schema validation (zod/joi/ajv) of the parsed object; signed/MAC'd
payloads verified before deserialize; avoid `node-serialize`/`funcster` for untrusted
input entirely.

**FP traps:** plain `JSON.parse` of trusted data with no reviver; `js-yaml` v4+ default
`load` misflagged as legacy unsafe; `serialize-javascript` used for **output** only.

---

## CWE-501 — Trust Boundary Violation (A04:2021 Insecure Design)

**Known recall gap: currently ZERO rules.** The bug: **unvalidated request data is
stored into a trusted server-side store** (session, server cache, identity context) and
later relied upon across a trust boundary (authz decisions, identity, redirects).

**Sinks — assignment of tainted request data into a trusted store [server]:**
- `req.session.<key> = TAINT` (express-session); spreading/`Object.assign` of `req.body`
  into `req.session`.
- `ctx.session.<key> = TAINT` (koa-session); `request.session.set(...)` /
  `request.session.<key> = TAINT` (@fastify/session, fastify-secure-session).
- **Privilege fields are the worst case:** `req.session.user`/`role`/`isAdmin` = TAINT.
- Passport `req.login(<object built from taint>)` / `serializeUser` storing unvalidated
  fields; NestJS `@Session()` mutated from `req.body`; next-auth/iron-session
  `session.user = TAINT` (unvalidated profile/claims).
- Storing taint into a process-wide trusted cache/`Map`/`app.locals`/`res.locals`
  (`node-cache`, `lru-cache`); writing taint into JWT claims later trusted server-side;
  `req.user`/`res.locals.user = TAINT` from a request body/header (identity spoof).

**Sources:** `req.body` (esp. `role`/`isAdmin`/`userId`/`email`/`accountId`),
`req.query`/`req.params`, `req.headers`/`req.get()` (`X-User-Id`, `X-Forwarded-*`),
`req.cookies`/`req.signedCookies`, OAuth/OIDC profile/claims **before** signature/issuer
validation, uploaded form fields.

**Sanitizers:** validate + typecheck request data (zod/joi/yup/class-validator) **before**
assigning to session; allowlist exactly which fields may enter the session (**never**
spread `req.body` into `req.session`); derive trusted identity/role from the authenticated
principal via DB lookup by verified id, not from request fields; re-verify OAuth/OIDC
signature/issuer/audience and map claims through an allowlist before storing; store only
opaque server-issued identifiers in session.

**FP traps:** assigning a server-derived/DB-looked-up value (not raw request data);
storing the user id from a *verified* JWT/session principal; validated-then-stored (zod
parse result → taint cleared); framework-managed fields (`session.id`, CSRF token).

**Rule shape:** `mode: taint`, sources = request data, sink = assignment into
`req.session.*` / `ctx.session.*` / `req.user` / trusted cache, sanitizer = a validation
call (zod/joi `parse`, `class-validator`, explicit typecheck) on the path. Highest-value
narrow variant: taint flowing specifically into `session.role`/`session.isAdmin`/
`session.user` (privilege escalation).

---

## TypeScript/Node high-value additional classes

### CWE-1321 — Prototype Pollution (A08:2021)
**The signature Node vulnerability class.** Sinks: recursive merges of tainted objects —
lodash `_.merge`/`_.mergeWith`/`_.defaultsDeep`/`_.set`/`_.setWith`/`_.zipObjectDeep`,
jQuery `$.extend(true, ...)`, `deepmerge`/`deep-extend`/`merge-deep`/`hoek.merge`/
`object-path.set`/`dot-prop`/`set-value`; `Object.assign`/spread when keys include
`__proto__` (from parsed JSON); manual `obj[k1][k2] = v` with tainted `kN`; `qs.parse` /
`body-parser extended:true` deep nesting; `minimist`/`yargs` (CVE-2020-7598). Pollution is
a **gadget** — it escalates to DoS, authz bypass, or RCE via downstream sinks.
**Sanitizers:** `Object.create(null)` / `Map`; reject `__proto__`/`constructor`/
`prototype` keys; `secure-json-parse`/`bourne`; `Object.freeze(Object.prototype)`; schema
validation with `additionalProperties:false`.

### CWE-943 — NoSQL Injection
Passing `req.body`/`req.query` *objects* directly into Mongo `find`/`findOne`/Mongoose
queries enables operator injection (`$ne`/`$gt`/`$regex` auth bypass) and `$where`/`$expr`/
`$function`/`mapReduce` JS execution; also CouchDB selectors, Redis `EVAL` Lua,
Elasticsearch `query_string`. **Sanitizers:** `express-mongo-sanitize`/`mongo-sanitize`
(strip `$`/`.` keys), scalar coercion (`String(...)`), schema casting, disable server-side
JS.

### CWE-601 — Open Redirect
`res.redirect`/`res.location`/`res.set('Location')` (Express), Koa `ctx.redirect`, Fastify
`reply.redirect`, NestJS `@Redirect`, Next.js `redirect`/`NextResponse.redirect`; browser
`location =`/`assign`/`replace`/`window.open`. Sources: `returnUrl`/`next`/`redirect`/
`continue` params, `Referer`. **Sanitizers:** same-origin path allowlist; reject `//`,
`/\`, scheme/host; require a single leading `/`; token→URL mapping.

### CWE-1336 — Server-Side Template Injection (SSTI)
The sink is compiling **user input as the template** (not as data): `Handlebars.compile`,
`ejs.render`/`compile`, `pug.compile`/`render`, `nunjucks.renderString`, `Mustache.render`,
lodash `_.template`, `doT`/`dustjs`/`eta`/`squirrelly`. **Sanitizers:** pass user data only
as the render **context**; logic-less/sandboxed/precompiled templates; template-name
allowlist.

### CWE-611 — XXE / XML Injection
`libxmljs(2).parseXml(..., { noent: true })` / `dtdload`/`dtdvalid`, `xmldom`/`node-libxml`
with external entities, `sax`/`expat`/`fast-xml-parser` with entity/DTD processing, SOAP
clients (`strong-soap`/`soap`), `xml2js` entity expansion; XPath injection via
`xpath.select(TAINT_expr)`. **Sanitizers:** disable DTD/external entities (default for most
JS parsers), prefer JSON, parameterize/allowlist XPath.

### CWE-94 — Code Injection (eval / require / vm)
`eval`, `new Function`, `setTimeout`/`setInterval` string arg, `vm.runInNewContext`/
`runInThisContext`/`compileFunction` (**not a security boundary** — `vm2`/`safe-eval`/
`static-eval` are all bypassable), dynamic `require(TAINT)`/`import(TAINT)`,
`module._compile`, `new Worker(TAINT, { eval:true })`, `mathjs.evaluate`/`expr-eval`
(sandbox-escape history). **Sanitizers:** avoid `eval`/`Function`/`vm` on untrusted input;
use `JSON.parse` for data; allowlist dynamic-import specifiers. **FP traps:** constant
literal arg; static/allowlisted import specifier; `setTimeout` with a function reference.

---

## Sources (authoritative)

- OWASP Cross-Site Scripting Prevention Cheat Sheet —
  https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html
- OWASP Node.js Security / DOM-based XSS Prevention Cheat Sheets; OWASP Top 10 2021.
- CWE-501 Trust Boundary Violation — https://cwe.mitre.org/data/definitions/501.html
- CWE-1321 Prototype Pollution; CWE-943 NoSQL Injection; CWE-1336 SSTI; CWE-611 XXE (MITRE).
- Node.js `child_process` docs — https://nodejs.org/api/child_process.html ;
  Node.js `vm` ("not a security mechanism") — https://nodejs.org/api/vm.html
- Angular Security / DomSanitizer — https://angular.dev/best-practices/security ,
  https://angular.dev/api/platform-browser/DomSanitizer
- Snyk: "Preventing SSRF in Node.js" — https://snyk.io/blog/preventing-server-side-request-forgery-node-js/ ;
  "Security concerns of the Node.js vm module" — https://snyk.io/blog/security-concerns-javascript-sandbox-node-js-vm-module/
- nodejs-security.com: "Prisma Raw Query Leads to SQL Injection? Yes and No" —
  https://www.nodejs-security.com/blog/prisma-raw-query-sql-injection
- "Silent Spring: Prototype Pollution Leads to RCE in Node.js" — https://arxiv.org/pdf/2207.11171
- Snyk vuln DB: lodash.merge prototype pollution (CVE-2018-3721 / CVE-2018-16487);
  minimist (CVE-2020-7598); TypeORM (CVE-2020-8158); ejs (CVE-2022-29078).
