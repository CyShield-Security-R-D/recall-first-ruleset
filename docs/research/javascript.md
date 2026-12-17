# JavaScript / TypeScript / Node.js SAST Detection Knowledge Base (DKB)

**Scope:** JS/TS source taint-analysis rules for the vygl-rules project (server-side
Node and browser/SPA code).
**Priority:** RECALL. The sink inventory must be exhaustive enough that detection rules
miss no variant/alias/wrapper. Precision is recovered with the `sanitizers` and
`fp_traps` lists, not by shrinking sink coverage.

This document is the human-readable companion to `javascript.yaml` (machine-readable,
consumed by rule work). Where the two disagree, `javascript.yaml` is authoritative for
the literal sink/source strings.

## How to read this

For each vulnerability class:
- **Sinks** — the dangerous call that, given tainted input, realises the bug. Listed
  exhaustively (every common library + import style).
- **Sources** — where untrusted data enters. The Node web source set is largely shared
  across classes (`req.query`/`params`/`body`/`headers`/`cookies` for Express, plus
  Koa/Fastify/NestJS equivalents and browser DOM sources for client-side classes), so it
  is repeated deliberately per class for self-contained rule authoring.
- **Sanitizers** — calls/patterns that neutralise taint and should cut a finding.
- **FP traps** — patterns that *look* like the sink but are safe; encode these as
  `pattern-not` / `pattern-not-inside` / `pattern-sanitizers` to hold precision.

### JS-specific taint mechanics (read first)

- **Template literals** (`` `... ${x} ...` ``) are the dominant string-build idiom — the
  JS analogue of Java `+` concatenation. They are where most injection enters.
- **Dynamic/computed members** — `obj[userKey]`, `Object.assign`, spread `{...x}`, and
  destructuring all propagate taint. This makes prototype pollution and mass-assignment
  uniquely JS problems.
- **Import-style agnostic** — a sink must match regardless of `require('child_process')`,
  `const {exec} = require(...)`, `import cp from`, `import {exec} from`, or aliasing.
  Rules should match the call shape, not a fixed binding name.
- **Promisified / async** — `util.promisify(exec)`, `await pool.query(...)`, and the
  `fs/promises` API mirror the callback APIs; cover both.
- Prefer `mode: taint` (sources + sinks + sanitizers). Reserve single-pattern rules for
  "dangerous API present" / misconfiguration (e.g. `node-serialize.unserialize`,
  `vm2`, `libxmljs {noent:true}`, `bypassSecurityTrust*`).

---

## CWE-89 — SQL Injection (A03:2021 Injection)

**Coverage themes (recall-critical):**
- **Drivers:** `pg` (`Client/Pool.query`), `mysql`/`mysql2` (`.query`, `.execute`),
  sqlite (`better-sqlite3` `.prepare/.exec`, `sqlite3` `.run/.get/.all`, `node:sqlite`),
  `mssql` (`Request.query/batch`), `oracledb` (`.execute/.executeMany`).
- **Critical nuance (same as Java):** a prepared/`execute` call is safe **only when the
  SQL text is a constant**. If the query string was built with a template literal or `+`
  on tainted input, the `$1`/`?`/`:named` placeholders do nothing — still injectable.
  Detect taint into the *query-string argument*, not the presence of `.execute`.
- **Query builders / ORMs — the escape hatches are the sinks:** Knex `raw`/`whereRaw`/
  `orderByRaw`/`havingRaw`/`groupByRaw`/`joinRaw`/`fromRaw`; Sequelize `.query`,
  `sequelize.literal`; TypeORM `.query`, `createQueryBuilder().where(string)`; Prisma
  `$queryRawUnsafe`/`$executeRawUnsafe` (and `$queryRaw` only when built with
  `Prisma.raw`/concat); Drizzle `sql.raw`; pg-promise `:raw`/`:name` modifiers.

**Sanitizers:** parameterized query with **constant SQL** + values array
(`client.query('... $1', [id])`, `connection.execute('... ?', [id])`); query-builder
bound methods (`.where('col', val)`, `.whereIn`); Prisma typed client or `$queryRaw`
tagged template with `${}` (auto-parameterized); allowlist mapping for un-bindable
identifiers (table/column/`ORDER BY` direction); `Number()` coercion of a numeric token.

**FP traps:** constant SQL; tagged-template ORMs where `${}` is auto-bound (Prisma.sql,
Slonik `sql``); column-name allowlist constants; migration/seed scripts.

---

## CWE-943 — NoSQL Injection (A03:2021 Injection)

**Two distinct bugs — cover both:**
1. **Operator injection.** Passing a raw `req.body`/`req.query` *value* that is an object
   lets attacker supply `{$gt:''}`, `{$ne:null}`, `{$regex:...}` → auth bypass / data
   exfil. The taint is the **object shape**, not a string. Sinks: `Collection.find/
   findOne/updateOne/updateMany/deleteOne/aggregate/countDocuments(filter)` (native
   driver) and the Mongoose equivalents `Model.find/findOne/findOneAndUpdate/...`.
2. **Server-side JS execution.** `$where: <string>`, aggregation `$function`/
   `$accumulate`, and `mapReduce` run JS in the DB — string concat there is true code
   injection. Mongoose `Model.$where` and `populate({match})` (≤8.8.2 copied `$where`
   verbatim) are easily-missed variants.

**Sanitizers:** `express-mongo-sanitize`/`mongo-sanitize` (strip keys starting `$`/`.`);
coerce every value to a primitive (`String(x)`/`Number(x)`) before the filter; schema
validation rejecting objects where scalars expected (Joi/Zod/Ajv); disable MongoDB
server-side JS to kill the `$where` sink; prefer `$expr`/typed builders.

**FP traps:** explicitly coerced values (`{email: String(req.body.email)}`); constant
filters; `ObjectId(req.params.id)` (throws on non-hex).

---

## CWE-79 — Cross-Site Scripting (A03:2021 Injection)

**Three families:**
- **(A) DOM write sinks (browser):** `innerHTML`, `outerHTML`, `insertAdjacentHTML`,
  `document.write/writeln`, `Range.createContextualFragment`, `el.srcdoc`,
  jQuery `.html()/.append()/.prepend()/.before()/.after()/.replaceWith()/.wrap()` (HTML
  string form), `$.parseHTML`, `setAttribute('href'|'src','javascript:'+x)`, `el.style=x`.
- **(B) Code-exec sinks that yield XSS:** `eval`, `new Function`, `setTimeout/setInterval`
  with a **string** first arg, `location`/`location.href/.assign/.replace` with a
  `javascript:` scheme, `window.open(javascript:...)`.
- **(C) Framework escape hatches** (default rendering is safe; these bypass it):
  React `dangerouslySetInnerHTML={{__html:x}}` and `<a href={x}>`/`<iframe src={x}>` with
  non-constant URLs; Angular `DomSanitizer.bypassSecurityTrust{Html,Script,Style,Url,
  ResourceUrl}` and `[innerHTML]` / `Renderer2.setProperty(el,'innerHTML',x)`; Vue
  `v-html`; Svelte `{@html x}`; Lit `unsafeHTML`; Ember `{{{x}}}`.
- **Server-side reflected/stored:** `res.send/write/end(html)`, `ctx.body=html`,
  `res.render` where the template emits unescaped (`<%- %>` EJS, `{{{ }}}` Handlebars,
  `|safe` Nunjucks).

**Sources (browser):** `location.href/search/hash/pathname`, `document.URL/referrer/
baseURI`, `window.name`, `URLSearchParams`, `postMessage event.data`, `document.cookie`,
storage reads, fetch/XHR response bodies rendered as HTML. **(server):** same `req.*` set.

**Sanitizers:** `DOMPurify.sanitize` (safe config) before `innerHTML`; `textContent`/
`innerText`/`createTextNode` (text, not HTML); JSX `{x}` / Vue `{{ }}` / Angular `{{ }}`
auto-escape; template-engine default escaping (`<%= %>`, `{{ }}`, Nunjucks autoescape,
Pug `#{ }`); output encoders (`he.encode`, `escape-html`, `lodash.escape`,
`validator.escape`); URL-scheme allowlist before `href`/`src`; Trusted Types CSP.

**FP traps:** constant `innerHTML`; `textContent`/`innerText` assignment;
`dangerouslySetInnerHTML` fed `DOMPurify.sanitize(...)`; constant or function-reference
`setTimeout`; JSX `{variable}` *text* interpolation (escaped) — but `href={variable}` is
**not** safe.

---

## CWE-78 — OS Command Injection (A03:2021 Injection)

**Coverage themes (recall-critical):**
- **Always-shell sinks:** `child_process.exec`, `execSync`, `shelljs.exec`, `node-cmd`,
  `execa.command(string)`, `execa(..., {shell:true})`.
- **Conditionally-safe sinks:** `spawn`/`spawnSync`/`execFile`/`execFileSync`/`fork`/
  `cross-spawn` are safe **only** when `shell:false` (the default) **AND** args are passed
  as a separate **array** **AND** the command name is constant. `{shell:true}` re-introduces
  the shell; a **tainted command name** (1st arg) is command injection even without a shell.
- Cover promisified (`util.promisify(exec)`) and `await` forms, plus `ssh2` `exec`.

**Sanitizers:** `spawn/execFile` with `shell:false` + constant command + array args;
strict allowlist of command names; tight arg regex (flag if too loose); `shell-quote.quote`
on every interpolated token; avoid shelling out entirely (native `fs`/`dns`/etc.).

**FP traps:** `spawn('git', ['log', userArg], {shell:false})`; `execFile` with constant
binary + array args; constant command string; command name from a fixed allowlist.

---

## CWE-94 — Code Injection (eval / dynamic require / vm) (A03:2021 Injection)

Server-side RCE distinct from XSS-eval. Sinks: `eval`, `new Function`/`Function`,
`setTimeout/setInterval` with string body, `vm.runInThisContext/runInNewContext/
runInContext/compileFunction`, `new vm.Script().runInContext`, **`vm2` NodeVM/VM.run**
(deprecated, known-escapable — not a sandbox), `isolated-vm` misuse, **`require(x)` /
`import(x)` with tainted specifier** (arbitrary module load → RCE gadget),
`Module._compile/_load`, `process.dlopen`.

**Sanitizers:** never `eval` untrusted (use `JSON.parse` for data); allowlist for dynamic
`require`/`import`; evaluate math via a real parser (`mathjs` with restricted scope,
`expr-eval`), not `eval`.

**FP traps:** constant string to `eval`/`Function`; `JSON.parse` (data, not code — flag
only when a reviver executes); dynamic `require` joined under a fixed allowlisted base.

---

## CWE-22 — Path Traversal / Arbitrary File Access (A01:2021 Broken Access Control)

**Critical nuance:** `path.join`/`path.resolve` **do not sanitize** — they normalize
`../` and can still escape the base, and an **absolute** tainted segment passed to
`path.join` overrides the base entirely. The safe pattern is a **post-resolve containment
check** (`path.resolve(base,u).startsWith(base + path.sep)`), not the presence of
`path.join`.

**Sinks:** the whole `fs` surface in sync/callback/`fs.promises` forms (`readFile`,
`writeFile`, `appendFile`, `open`, `createReadStream`/`createWriteStream`, `readdir`,
`unlink`/`rm`/`rmdir`, `copyFile`/`cp`/`rename`, `stat`/`lstat`/`access`/`realpath`/
`readlink`, `truncate`/`chmod`/`chown`, `mkdir`); Express `res.sendFile`/`res.download`/
`res.render(view)` (tainted view), `express.static`/`serve-static`/`send`;
Koa/Fastify `@fastify/static`; **Zip-Slip** via `tar.extract`/`unzip`/`adm-zip
extractAllTo` (entry names); `multer` dest/filename from `originalname`; `glob`/
`fast-glob` patterns; `require(path)`/`import(path)` (overlaps CWE-94).

**Sources:** `req.params/query/body` (filenames/paths/ids), `req.headers`, **archive entry
names** (Zip-Slip), multipart `originalname`/`filename`, `process.argv`.

**Sanitizers:** `path.basename(u)` then join under a fixed base; resolve + `startsWith`
containment; `res.sendFile(name, {root: SAFE_DIR})`; filename allowlist; reject
`../`/null-byte patterns; `sanitize-filename`.

**FP traps:** `path.join` under a fixed base **followed by** a containment check; constant
path; filename mapped from a DB id; `res.sendFile` with constant `{root}`.

---

## CWE-918 — SSRF (A10:2021 SSRF)

**Critical nuance:** validation must resolve and check the **final IP** (block private
`10/8 172.16/12 192.168/16`, loopback `127/8`/`::1`, link-local/metadata
`169.254.169.254`, `0.0.0.0`, IPv6 `fc00::/7`) **and** handle redirects/DNS-rebinding — a
host allowlist on the *original* URL is bypassable via redirect or DNS rebind.

**Sinks:** node core `http(s).request/get`, global `fetch`/`undici`, `net.connect`/
`tls.connect`, `dns.lookup` driving a connect; HTTP clients `axios`(+`axios.create
baseURL`), `got`, `request`/`request-promise`, `node-fetch`, `superagent`, `needle`,
`phin`, `ky`, `bent`, `wreck`; higher-level `new WebSocket(url)`, `socket.io-client`,
headless browsers `puppeteer/playwright page.goto`, image/PDF/SVG remote fetchers
(`sharp`/`jimp`/`pdfkit`), webhook/URL-preview/oEmbed/RSS fetchers, cloud SDKs with
user endpoint, ldap/redis/amqp connects with tainted host.

**Sanitizers:** exact-host allowlist via `new URL().hostname`; DNS-resolve + private/
metadata-IP block before connect; disable/pin redirects (`maxRedirects:0`) or re-validate
each hop; scheme allowlist (https only; reject `file:`/`gopher:`/`ftp:`/`dict:`/`data:`);
egress proxy / `ssrf-req-filter` / `request-filtering-agent`; fixed `baseURL` + constrained
path.

**FP traps:** constant/static URL or fixed baseURL with allowlisted path;
exact-host-allowlist + IP-pinned target; hardcoded internal service host; `new URL(u)` used
only for parsing/validation (not fetched).

---

## CWE-502 — Insecure Deserialization (A08:2021 Integrity Failures)

**Critical nuance:** `JSON.parse` *alone* is safe (data only). The danger is libraries
that **revive functions or run code**: `node-serialize.unserialize` (`_$$ND_FUNC$$_` IIFE
→ RCE, CVE-2017-5941), `funcster.deepDeserialize` (`__js_function`), `serialize-to-js`,
`cryo.parse`, `js-yaml.load` legacy default (`!!js/function`, `!!js/eval`),
`serialize-javascript` output later eval'd (CVE-2020-7660). Also custom `JSON.parse`
revivers that instantiate from data, and `__proto__` keys in parsed JSON (overlaps
prototype pollution). RSC payload deserialization (CVE-2025-55182 class) is an emerging
variant.

**Sources:** `req.body`/`req.cookies` (esp. base64 blobs), `req.headers` (serialized
tokens), MQ/Redis payloads from untrusted producers, uploaded `.yaml`/serialized files.

**Sanitizers:** `JSON.parse` data-only + schema validation; `js-yaml.load(x, {schema:
yaml.JSON_SCHEMA})` / `safeLoad`; HMAC-sign + verify blobs before deserializing; reject
`__proto__`/`constructor`/`prototype` keys; never use node-serialize/funcster/cryo on
untrusted input.

**FP traps:** `JSON.parse` with no reviver not feeding a query/proto sink; `js-yaml.load`
with explicit `JSON_SCHEMA`/`CORE_SCHEMA`; deserializing integrity-verified app-internal
data.

---

## CWE-1321 — Prototype Pollution (gadget-dependent: DoS/RCE; A03 Injection)

**JS-specific.** Tainted keys `__proto__`/`constructor`/`prototype` flowing into a
recursive merge/set/clone, or into computed bracket assignment `obj[a][b]=c`, pollute
`Object.prototype` and enable gadget-driven RCE/DoS/auth-bypass (see *Silent Spring*,
arXiv 2207.11171).

**Sinks:** recursive merge/extend/set — lodash `merge`/`mergeWith`/`defaultsDeep`/`set`/
`setWith`/`update`/`zipObjectDeep`, `jQuery.extend(true, ...)`, `deepmerge`/`merge-deep`/
`merge-options`, hapi `hoek.merge/applyToDefaults`, `dot-prop set`, `object-path set/
ensureExists`, `set-value`/`deep-set`/`mixin-deep`/`assign-deep`, `deep-extend`/
`node.extend`; option parsers (`minimist` <1.2.6 CVE-2021-44906, `yargs`, `qs` deep,
`query-string`); `JSON.parse` then merge of `{"__proto__":{...}}`; computed
`obj[userKey][k]=v`; `Reflect.set`; Express `body-parser` `extended:true` nested keys
(`a[__proto__][x]`); nested multipart fields (`formidable`/`multiparty`).

**Sources:** `req.body` (JSON or urlencoded nested keys `a[__proto__][admin]=1`),
`req.query` (qs/extended urlencoded), `JSON.parse(userInput)` with `__proto__`/
`constructor.prototype`, config/CLI parsed by minimist/yargs, WS/IPC objects merged into
state.

**Sanitizers:** `Object.create(null)` for user-keyed maps; reject/strip
`{__proto__,constructor,prototype}` before merge; use `Map` for user-keyed dictionaries;
`Object.freeze(Object.prototype)` at startup; `secure-json-parse`/`@hapi/bourne`; patched
lodash ≥4.17.12; Ajv `additionalProperties:false`.

**FP traps:** merge of developer-controlled constant configs; shallow `Object.assign` with
primitives only; `Map`/`Set` for user-keyed storage; keys validated against an allowlist.

---

## CWE-501 — Trust Boundary Violation (KNOWN RECALL GAP — zero existing rules)

**The bug:** raw, unvalidated request data is written **across the trust boundary** into
the server-side **session** (or another trusted store later treated as authoritative —
`req.session`, JWT-backed claims, the `passport` user object), so untrusted input is
subsequently **trusted for authorization/identity**. This is the JS analogue of the Java
servlet `session.setAttribute(name, request.getParameter(...))` pattern.

**Detect:** a **source** (`req.body`/`query`/`params`/`headers`/`cookies`) flowing into a
**session/trusted-store write** with no intervening validation.

**Sinks:**
- `express-session`/`cookie-session`: `req.session.<prop> = req.body|query|params|
  headers|cookies.<x>`, `req.session[userKey] = <tainted>`, `Object.assign(req.session,
  req.body)`, `req.session.user = req.body`.
- Koa `ctx.session.<prop> = <tainted>`; Fastify `request.session.set(key, tainted)` /
  `@fastify/secure-session`; hapi `request.yar.set(key, tainted)`.
- Passport/auth: `done(null, req.body)` in `serializeUser`/verify; `req.login(req.body)`;
  manual `req.user = req.body|req.headers`.
- Tokens/claims: `jwt.sign(req.body, secret)`, `jwt.sign({...req.body}, secret)`, putting
  tainted `role`/`isAdmin` into a token; `res.cookie(name, tainted, {signed:true})` later
  trusted.
- Generic: `app.locals`/shared cache written with raw request then read as authoritative.

**Sources:** `req.body`/`query`/`params`/`headers`/`cookies` (Express);
`ctx.request.body`/`ctx.query`/`ctx.headers` (Koa); `request.body`/`request.headers`
(Fastify/hapi); `@Body()`/`@Query()`/`@Headers()` (NestJS); decoded-but-unverified token
payloads echoed into session.

**Sanitizers:** validate & whitelist specific fields with a schema (Zod/Joi/Ajv) and
assign only validated, typed values; explicit field-by-field copy of allowlisted
properties (**not** `Object.assign`/spread of the whole body); derive identity/authz from
the **authenticated principal**, never from request fields (`req.session.userId =
authenticatedUser.id`, never `= req.body.userId`); reject privileged fields
(`role`/`isAdmin`/`userId`) in the request when writing session; cast to expected
primitive before storing.

**FP traps:** storing a value **derived from verified authentication**; storing request
data that passed an explicit schema validator immediately prior; per-field assignment of
validated/typed properties; server-generated CSRF token/nonce stored in session.

---

## JavaScript-specific high-value classes

- **CWE-95 — SSTI:** compiling a template *from* untrusted input (vs passing untrusted
  *data* into a static template) is RCE in Node engines. Sinks: `handlebars.compile`,
  `ejs.compile`/`ejs.render(string)`, `pug.compile/render`, `nunjucks.renderString`/
  `new nunjucks.Template`, `doT.compile`, `underscore.template`/`lodash.template`,
  `eta`/`squirrelly`/`liquidjs parseAndRender` of a user template, plus `res.render`
  with a **tainted view name** (template-path injection). *FP trap:* `compile()` of a
  constant/file template, or passing user data as the *context* arg of a static template
  (that is XSS-scope, not SSTI).
- **CWE-1336 / expression eval:** `vm`/`vm2` of user code (not a sandbox), `safe-eval`/
  `static-eval`, `mathjs.evaluate(userExpr)` without restricted scope (import/createUnit
  gadgets), Angular `$parse`/`angular-expressions` of untrusted.
- **CWE-943 NoSQL & CWE-1321 prototype pollution** — the two most distinctively-JS
  classes, detailed above.
- **CWE-601 — Open Redirect:** `res.redirect(url)`, `ctx.redirect`, `reply.redirect`,
  `NextResponse.redirect`, `res.setHeader('Location', tainted)`, client `location.*`.
  Sanitize via internal-path allowlist (reject `//`/scheme/backslash) or same-origin
  `new URL(t, base).origin === base.origin`.
- **CWE-471 — Mass Assignment:** `Model.create(req.body)`, `new Model(req.body)`,
  `findByIdAndUpdate(id, req.body)`, `Object.assign(entity, req.body)`, Prisma
  `create({data: req.body})`. Sanitize via DTO allowlist (`lodash.pick`, NestJS
  `class-validator` `whitelist:true forbidNonWhitelisted:true`, Ajv/Zod `.strict()`).
  Distinct from CWE-501: the trusted store is the DB model, not the session.
- **CWE-1333 — ReDoS:** tainted string into `new RegExp(...)`, or user input tested
  against a catastrophically-backtracking regex (`(a+)+`, `(.*)*`). Mitigate with RE2,
  input length caps, `safe-regex`, `escape-string-regexp`.
- **CWE-90 LDAP / CWE-643 XPath / CWE-611 XXE:** present in Node but lower-frequency. Note
  for XXE that **most JS XML parsers are safe by default**; the bug is `libxmljs`
  `{noent:true}`/`dtdload`, explicit entity resolution in `sax`/`xml2js`, or SOAP libs over
  untrusted XML.

---

## Sources

- [OWASP Top 10 (2021)](https://owasp.org/Top10/) and [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/) — Injection, XSS Prevention, SQLi Prevention, SSRF, Deserialization, Mass Assignment cheat sheets.
- [OWASP XSS Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html)
- [Node.js Child Process docs](https://nodejs.org/api/child_process.html) and [SecureFlag — OS Command Injection in NodeJS](https://knowledge-base.secureflag.com/vulnerabilities/code_injection/os_command_injection_nodejs.html)
- [CWE-1321 (MITRE)](https://cwe.mitre.org/data/definitions/1321.html); [Snyk prototype-pollution advisories](https://security.snyk.io/) (lodash `merge`/`defaultsDeep` CVE-2018-3721/CVE-2018-16487); ["Silent Spring: Prototype Pollution Leads to RCE in Node.js" (arXiv 2207.11171)](https://arxiv.org/pdf/2207.11171)
- [HackTricks — NoSQL Injection](https://book.hacktricks.wiki/en/pentesting-web/nosql-injection.html); [Acunetix — MongoDB $where operator JS injection](https://www.acunetix.com/vulnerabilities/web/mongodb-where-operator-javascript-injection/)
- [PayloadsAllTheThings — SSTI JavaScript](https://github.com/swisskyrepo/PayloadsAllTheThings/blob/master/Server%20Side%20Template%20Injection/JavaScript.md); [Invicti — SSTI Node.js EJS](https://www.invicti.com/web-vulnerability-scanner/vulnerabilities/server-side-template-injection-nodejs-ejs)
- [node-serialize Insecure Deserialization (CVE-2017-5941) — Acunetix](https://www.acunetix.com/vulnerabilities/web/node-serialize-insecure-deserialization/); [serialize-javascript RCE CVE-2020-7660 (SentinelOne)](https://www.sentinelone.com/vulnerability-database/cve-2020-7660/); [PayloadsAllTheThings — Node Deserialization](https://github.com/swisskyrepo/PayloadsAllTheThings/blob/master/Insecure%20Deserialization/Node.md)
- [PortSwigger — Client-side prototype pollution](https://portswigger.net/kb/issues/00200316_client-side-prototype-pollution)
- CWE references: [CWE-89](https://cwe.mitre.org/data/definitions/89.html), [CWE-79](https://cwe.mitre.org/data/definitions/79.html), [CWE-78](https://cwe.mitre.org/data/definitions/78.html), [CWE-22](https://cwe.mitre.org/data/definitions/22.html), [CWE-918](https://cwe.mitre.org/data/definitions/918.html), [CWE-502](https://cwe.mitre.org/data/definitions/502.html), [CWE-501](https://cwe.mitre.org/data/definitions/501.html), [CWE-943](https://cwe.mitre.org/data/definitions/943.html).
