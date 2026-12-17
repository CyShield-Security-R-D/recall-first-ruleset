# Python SAST Detection Knowledge Base (DKB)

**Scope:** Python source taint-analysis rules for the vygl-rules project.
**Priority:** RECALL. The sink inventory must be exhaustive enough that detection
rules miss no variant/alias/wrapper. Precision is recovered with the `sanitizers`
and `fp_traps` lists, not by shrinking sink coverage.

This document is the human-readable companion to `python.yaml` (machine-readable,
consumed by rule work). Where the two disagree, `python.yaml` is authoritative for
the literal sink/source/sanitizer strings.

## How to read this

For each vulnerability class:
- **Sinks** — the dangerous call that, given tainted input, realises the bug. Listed
  exhaustively. `module.func(...)` / `obj.method(...)` means *any call* to that callable,
  including aliased imports (`from os import system as sh`) and methods on an instance of
  the relevant type. Rules should match on **both** the bound name and the qualified name.
- **Sources** — where untrusted data enters. Python's web source set is largely shared
  across classes (Flask `request.args/form/json`, Django `request.GET/POST/body`,
  FastAPI/Starlette params + Pydantic bodies, Tornado `get_argument`, aiohttp `request.query`,
  etc.), so it is repeated deliberately per class for self-contained rule authoring.
- **Sanitizers** — calls/patterns that neutralise taint and should cut a finding.
- **FP traps** — patterns that *look* like the sink but are safe; encode these as
  `pattern-not` / `pattern-not-inside` / `pattern-sanitizers` to hold precision.

Prefer `mode: taint` rules (sources + sinks + sanitizers). Reserve single-pattern rules
for "dangerous API present" / misconfiguration checks (e.g. `shell=True`, `yaml.load`
without SafeLoader, `Jinja2 autoescape=False`, `lxml` parser with `resolve_entities=True`).

### Two Python-wide detection nuances (apply to every class)
1. **Alias/import resilience.** `import subprocess as sp; sp.run(..., shell=True)`,
   `from os import system`, `from flask import request as req` must all match. Track the
   binding, not just the dotted literal.
2. **String-build taint flows.** Python interpolation is the dominant injection mechanic:
   f-strings (`f"... {x} ..."`), `%` formatting, `str.format`, `+` concatenation,
   `"".join`, `string.Template.substitute`. Any of these flowing user input into a sink
   argument is the taint. A "parameterized" call (`execute(sql, params)`) is still
   injectable if **the query string itself** was built this way.

---

## CWE-89 — SQL Injection (A03:2021 Injection)

**Coverage themes (recall-critical):**
- **DB-API 2.0 (PEP 249) is the universal core sink.** Every driver exposes
  `cursor.execute(query[, params])` / `executemany` — sqlite3, psycopg2/psycopg3,
  mysqlclient, PyMySQL, mysql-connector, oracledb/cx_Oracle, pyodbc, pymssql, pg8000,
  and the async ones (asyncpg, aiomysql, aiosqlite, databases). The bug is a tainted
  **query string**, not the presence of a params tuple. sqlite3 adds `executescript`
  (multi-statement, *no* params at all) — always dangerous with input.
- **SQLAlchemy escape hatches:** `text()` does **not** sanitize — only its `:bindparams`
  do. `Engine/Connection.execute(<plain str>)`, `exec_driver_sql`, `Session.execute(<str>)`,
  `from_statement(text(...))`, `order_by(text(...))`, `literal_column/column/table` with
  tainted identifiers. ORM high-level expressions (`Col == val`) are safe.
- **Django escape hatches:** `Model.objects.raw(sql)` and especially `QuerySet.extra(...)`
  (the classic Django SQLi vector — `select/where/tables/order_by`), `RawSQL`,
  `connection.cursor().execute`. Also **field-name injection** via tainted `order_by`/
  `values`/`values_list`. High-level `filter/get/Q` are auto-parameterized (safe).
- **Other engines:** Peewee `SQL()`/`raw()`/`execute_sql`, Tortoise/Pony raw, SQLModel
  `session.exec(text(...))`, `pandas.read_sql*` with f-string SQL, `dataset`/`records`.
- **NoSQL folded in:** PyMongo `$where` with user JS, and **operator injection** (raw
  request dict used as a query — `{'password': {'$ne': null}}`). See also CWE-943.

**Sanitizers:** parameterized DB-API (`?`/`%s`/`:name`/`$1`) with a **constant** query
string; SQLAlchemy `text(...).bindparams(...)` or Core constructs; Django ORM /
`raw(sql, params=[...])`; `psycopg2.sql.Identifier/Literal`; allowlist mapping for
un-parameterizable identifiers; `int()` cast of a numeric token.

**FP traps:** constant SQL; `%`/`.format`/f-string that only builds the **params** tuple;
ORM high-level calls; `text()` over a module-level constant; query string only logged.

---

## CWE-79 — Cross-Site Scripting (A03:2021 Injection)

**Coverage themes:**
- **Jinja2/Flask:** `render_template_string(<tainted>)` and `Template(<tainted>).render()`
  are XSS **and** SSTI→RCE. `Markup()`/`markupsafe.Markup()`, `{{ x|safe }}`,
  `{% autoescape false %}`, and `Environment(autoescape=False)` all disable escaping.
  Returning a raw HTML `str` from a view bypasses the template engine entirely.
- **Django:** `mark_safe()` / `SafeString`, `|safe`, `{% autoescape off %}`, and writing
  directly to `HttpResponse(<html>)` (bypasses the template autoescaper).
- **Autoescape-OFF-by-default engines are the silent recall gap:** **Mako**, Genshi,
  Cheetah, Chameleon do **not** autoescape — *every* `${var}` is a sink unless explicitly
  filtered. Tornado `RequestHandler.write`/`{% raw %}` too.
- **Direct response writers (framework-agnostic):** Starlette/FastAPI `HTMLResponse` /
  `Response(media_type='text/html')`, aiohttp `Response(text=..., content_type='text/html')`,
  Pyramid `Response`, raw WSGI `write`.

**Sanitizers:** keep Jinja2/Django autoescape ON; `markupsafe.escape`/`html.escape(quote=True)`/
`format_html`; `bleach.clean` allowlist for rich HTML; `json.dumps` for `<script>` data;
return JSON via `jsonify`/`JSONResponse`; context-correct encoders (OWASP XSS Cheat Sheet).

**FP traps:** autoescaped `{{ var }}` with no `|safe`/`Markup`/autoescape-off; `Markup()` over a
constant; `application/json`/`text/plain` responses; server-only strings never rendered in a browser.

---

## CWE-78 — OS Command Injection (A03:2021 Injection)

**Sinks — exhaustive across os / subprocess / asyncio / wrappers:**
- `os.system`, `os.popen` (and py2 `popen2/3/4`) — **always** go through `/bin/sh`.
- `subprocess.run/call/check_call/check_output/Popen` **with `shell=True`** — the string is
  handed to `/bin/sh -c`. `subprocess.getoutput`/`getstatusoutput` are **always shell**
  (no `shell=` flag to set).
- `os.exec*` / `os.spawn*` / `os.posix_spawn` families when the program is a shell or when
  argv is tainted.
- asyncio `create_subprocess_shell` (shell) and `create_subprocess_exec` when the program
  is an interpreter.
- Wrappers: `pty.spawn`, `pexpect.spawn/run`, fabric/invoke `run/local/sudo`, paramiko
  `exec_command`, plumbum, the `sh` library, `commands.*` (py2).

**Two distinct injection mechanics (both must be covered):**
1. **Shell interpretation** — `shell=True` (and `os.system`/`os.popen`/`getoutput`) make
   shell metacharacters (`; | & $() \`\` > <`) live. This is the primary sink.
2. **Interpreter injection** — even with `shell=False` and an args **list**, if `argv[0]`
   is itself a shell/interpreter (`sh -c`, `bash -c`, `cmd /c`, `powershell -Command`,
   `python -c`, `perl -e`, `awk`, `find -exec`) the remainder is interpreted and tainted
   input is still dangerous. Flag the interpreter-`-c`/`-e` + tainted-arg pattern.

**Sanitizers:** `shell=False` (default) **and** args as a **list** of separate elements with a
fixed program; each user value its own argv element (not concatenated); `shlex.quote()` per arg
*only* when `shell=True` is unavoidable; command/arg allowlists; replace user filenames with
UUIDs (OWASP Command Injection Cheat Sheet); use native libraries instead of shelling out.

**FP traps:** `subprocess.run([...], shell=False)` list form with no interpreter; fully constant
command; `shell=True` over a constant; `shlex.quote` applied to every interpolated value.

---

## CWE-22 — Path Traversal / Arbitrary File Access (A01:2021 Broken Access Control)

**Coverage themes:**
- **File IO:** built-in `open`, `io.open`, `pathlib.Path.open/read_text/write_bytes/...`,
  `codecs.open`, `gzip/bz2/lzma.open`, `os.open`, plus the mutating ops (`os.remove`,
  `os.rename`, `os.mkdir/makedirs`, `os.chmod`, `os.symlink`) and directory walks.
- **shutil / archives (Zip Slip):** `shutil.copy*/move/rmtree/unpack_archive`,
  `tarfile.extract/extractall`, `zipfile` manual member handling, `py7zr`/`rarfile`/`patoolib`.
  **Critical nuance:** `zipfile.extractall` sanitizes member paths (CPython ≥2.7.4), but
  `tarfile.extractall` is **unsafe** pre-3.12 (or without `filter='data'`), and manually
  opening/writing archive members re-introduces traversal in both.
- **Framework file-serving:** Flask `send_file(join(...))` / `send_from_directory(dir, name)`,
  Django `static.serve` / `FileResponse(open(...))`, Starlette/FastAPI `FileResponse`/`StaticFiles`,
  aiohttp `web.FileResponse`/static with `follow_symlinks`, Tornado `StaticFileHandler`,
  bottle `static_file`.
- **Path-construction nuance:** `os.path.join(base, user)` — if `user` is **absolute** or
  contains `..`, it escapes `base`. `Path(base) / user` behaves the same. The join is only
  a sink when combined with an open/serve operation.
- **Template/LFI:** Jinja2 `FileSystemLoader.get_source(<tainted name>)`, dynamic
  `importlib`/`__import__`.

**Sanitizers:** `werkzeug.utils.secure_filename` for upload names; `os.path.realpath`/
`Path.resolve()` **then** verify it `startswith` the base / `Path.is_relative_to(base)`;
`os.path.basename` when only a filename is expected; `send_from_directory` (uses safe_join);
allowlist / token→fixed-path indirection; reject `..`, leading `/`, null bytes, drive letters.

**FP traps:** join with a constant/allowlisted token; `send_from_directory` used correctly;
`secure_filename` applied before use; `zipfile.extractall` (sanitized); realpath+containment check present.

---

## CWE-918 — Server-Side Request Forgery (A10:2021 SSRF)

**Sinks — exhaustive across HTTP clients and transports:**
- **requests:** `requests.get/post/.../request`, `Session().get/.../send`.
- **urllib / urllib3:** `urllib.request.urlopen/Request/urlretrieve`, `urllib3.PoolManager().request/urlopen`,
  `http.client.HTTP(S)Connection`.
- **async/modern:** `httpx` (Client/AsyncClient), `aiohttp.ClientSession`, `tornado.httpclient.fetch`,
  `treq`, `httplib2`.
- **lower-level / other transports:** `pycurl` `setopt(URL, ...)`, `socket.create_connection`,
  `ftplib/smtplib/poplib/imaplib`, `xmlrpc.client.ServerProxy`, zeep/suds SOAP, headless browsers
  (selenium/playwright/pyppeteer), and **data loaders that fetch URLs**: `feedparser.parse`,
  `pandas.read_csv/read_json/read_html`, `lxml.etree.parse(<url>)`, PDF renderers
  (weasyprint/wkhtmltopdf/xhtml2pdf). The high-value real-world shapes are webhooks,
  URL-preview/image-proxy, avatar/logo fetch, and SAML/OIDC metadata fetch.

**Sanitizers:** scheme allowlist (http/https) + host/domain allowlist; resolve hostname→IP and
**block** RFC1918 / loopback / link-local / reserved ranges **and re-check after DNS** (DNS-rebinding);
block cloud-metadata IPs (169.254.169.254, GCP `metadata.google.internal`, `fd00:ec2::254`);
disable or re-validate redirects; parse with `urllib.parse.urlparse` and validate `scheme`/`netloc`
(not substring match); route through an SSRF-safe wrapper / egress proxy.

**FP traps:** URL is a constant or from trusted config; host validated against an allowlist first;
only a fixed path appended to a constant base (host not user-controlled).

---

## CWE-502 — Deserialization of Untrusted Data (A08:2021 Integrity Failures)

**Coverage themes (recall-critical):**
- **pickle family — RCE by design** (via `__reduce__`): `pickle.load(s)`, `pickle.loads`,
  `cPickle`/`_pickle`, `Unpickler.load`, **and the many pickle-backed wrappers** that are
  easy to miss: `dill`, `cloudpickle`, `joblib.load`, `pandas.read_pickle`,
  `numpy.load(allow_pickle=True)`, `torch.load` (pre-2.6 default), `shelve.open` (pickle-backed),
  `jsonpickle.decode`. `marshal.load(s)` loads code objects → RCE.
- **YAML:** `yaml.load` without `SafeLoader` (== Full/Unsafe in older PyYAML),
  `yaml.unsafe_load`, `Loader=yaml.Loader/FullLoader/UnsafeLoader`, `ruamel.yaml(typ='unsafe')`,
  and `!!python/object` tags.
- **Framework wiring:** Django `SESSION_SERIALIZER=PickleSerializer`, `django.core.signing.loads`
  with a pickle serializer, celery/kombu with `serializer='pickle'` (task-message deserialization),
  Pyro/rpyc unsafe modes. Cache backends (redis/memcached) pickle-serializing poisonable values.
- **Confusable safe APIs:** `ast.literal_eval` and `json.loads` are **safe** — do not flag them.

**Sanitizers:** `yaml.safe_load`/`SafeLoader`; `json.loads`; `ast.literal_eval`;
`numpy.load(allow_pickle=False)`; `torch.load(weights_only=True)` / `safetensors`;
celery `accept_content=['json']`; Django `JSONSerializer` (default); HMAC-integrity-protected
**non-pickle** payloads; restricted `Unpickler.find_class` allowlist (defense-in-depth only).

**FP traps:** pickle/yaml of a trusted, integrity-protected, non-attacker-controlled source
(constant file shipped with the app); `yaml.safe_load`; `ast.literal_eval`; `json.loads`;
`torch.load(weights_only=True)`/safetensors.

---

## CWE-501 — Trust Boundary Violation (A04:2021 Insecure Design) — KNOWN RECALL GAP (zero existing rules)

**What it is.** Storing **unvalidated request data directly into the session store** blurs the
trust boundary: data that is untrusted on arrival becomes implicitly trusted once it lives in
the session, and the app later relies on it (sometimes for authorization). Per MITRE CWE-501 and
the OpenSSF Secure-Coding Guide for Python, the fix is to **validate/normalize across the boundary
before it is stored**.

**Detection model.** `mode: taint` —
- **Source** = any web request accessor (the same set as CWE-89: Flask `request.args/form/json/
  cookies/headers`, Django `request.GET/POST/body/COOKIES/headers` + URL kwargs, FastAPI/Starlette
  query/path/body/form/header/cookie params + Pydantic bodies, Tornado `get_argument*`, aiohttp
  `request.query/post()/json()`, Pyramid/Bottle/Sanic/Falcon/CherryPy/web2py accessors).
- **Sink** = a **write into the session**:
  - Flask/Quart: `session[k] = <tainted>`, `session.update(...)`, `session.setdefault(...)`.
  - Django: `request.session[k] = <tainted>`, `.update(...)`, `.setdefault(...)`.
  - Starlette/FastAPI: `request.session[k] = <tainted>` (SessionMiddleware).
  - Pyramid `request.session[...]`, `aiohttp_session` `session[...]`, Tornado
    `set_secure_cookie`/`self.session[...]`, bottle/beaker, cherrypy `cherrypy.session[...]`,
    flask-session backends, web2py `session.<attr>`.
  - **Broader CWE-501:** writing request data into structures later **trusted for authz** —
    `role`/`is_admin`/`tenant`/`user_id` in session, JWT/cookie claims, app config, feature flags.

**Sanitizers (taint cleared before the write):** schema validation/coercion (Pydantic model,
marshmallow, Django form/serializer `cleaned_data`, WTForms, voluptuous, cerberus, jsonschema);
allowlist mapping user input → a server-controlled value; type coercion + range/enum/regex check;
**never** store authz fields from the request — derive them server-side from the authenticated
identity; store only an opaque ID and resolve trusted attributes on read.

**FP traps:** storing an already-validated/normalized value (`form.cleaned_data[...]`, a Pydantic
field) into session; storing a **server-derived** value (`current_user.id`, a generated UUID/token);
storing a value chosen from a fixed allowlist by user input (the stored value is trusted);
**reading** from session (`session.get`) — only **writes** of tainted data are the sink;
framework-managed keys (CSRF tokens the framework sets).

---

## Python-specific high-value classes (beyond the required 7)

### CWE-94 — Code Injection (eval/exec/dynamic code)
Sinks: `eval`, `exec`, `compile`, `code.InteractiveInterpreter.runsource/runcode`,
`__import__`/`importlib.import_module` with tainted module, Python-2 `input()`/`execfile`,
`pandas.eval`/`DataFrame.eval`/`query`, `numexpr.evaluate`, dynamic `type(name, bases, dict)`,
`marshal.loads` of code (overlaps CWE-502), and SSTI reaching eval (overlaps CWE-79).
Sanitizers: `ast.literal_eval`, dedicated safe expression evaluators (`asteval`, `simpleeval`)
with no builtins, allowlists, structured config instead of code. **FP trap:** `ast.literal_eval`
is safe and frequently misflagged as `eval`.

### CWE-611 — XXE / XML Injection
Sinks: `lxml.etree.parse/fromstring/XML` with a parser allowing entities
(`resolve_entities=True`/`load_dtd=True`/`no_network=False`), the `XMLParser(...)` misconfig
itself, stdlib `xml.dom.minidom`/`xml.sax`/`pyexpat`/`xml.etree` (entity expansion / billion-laughs),
`lxml.objectify`, BeautifulSoup with `xml`/`lxml-xml`, zeep/suds. Sources: untrusted XML/SOAP/SAML/
SVG/DOCX uploads. Sanitizers: **defusedxml** drop-in parsers; lxml
`XMLParser(resolve_entities=False, no_network=True, load_dtd=False)`; `forbid_dtd/entities/external`;
entity-expansion size limits. FP traps: defusedxml; lxml explicitly hardened; constant/trusted XML.

### CWE-601 — Open Redirect
Sinks: Flask `redirect`, Django `redirect`/`HttpResponseRedirect`, Starlette/FastAPI
`RedirectResponse`, aiohttp `HTTPFound`, Pyramid/bottle/tornado redirects, raw `Location` header.
Sources: `next`/`url`/`returnUrl`/`callback`/OAuth `redirect_uri` params. Sanitizers:
`django.utils.http.url_has_allowed_host_and_scheme`, relative-path-only / same-origin allowlist,
reject `//evil` and backslash tricks, token→target mapping. FP traps: redirect to a named route
(`url_for`/`reverse`); `url_has_allowed_host_and_scheme` present.

### CWE-943 / CWE-90 — NoSQL / Cypher / CQL / LDAP Injection
Sinks: PyMongo `$where`/`$expr`/mapReduce with user JS, **operator injection** (raw request dict as
query), MongoEngine/Motor raw, Cassandra CQL f-strings, Neo4j Cypher f-strings, Redis Lua `eval`,
Elasticsearch concatenated bodies, LDAP `search(filter=<concatenated>)`. Sanitizers: typed-schema
validation (reject `$`-prefixed keys / non-scalar where scalar expected), parameterized CQL/Cypher/ES,
no server-side JS on input, `ldap.filter.escape_filter_chars`. FP traps: scalar schema-validated query;
parameterized/bind-param queries; constant query.

### CWE-330 / CWE-338 — Insecure Randomness (security context)
Sink-presence rule: `random.*` (and `numpy.random.*`) used for tokens/passwords/session-ids/OTP/
CSRF/password-reset/API keys. Sanitizers: the `secrets` module (`token_urlsafe`/`token_hex`/
`randbelow`/`SystemRandom`), `os.urandom`, `uuid.uuid4`. FP trap: `random` used for non-security
purposes (jitter, sampling, simulations, UI shuffling).

---

## Sources

- OWASP Cheat Sheets: SQL Injection Prevention, Cross-Site Scripting Prevention, OS Command
  Injection Defense, Server-Side Request Forgery Prevention, Deserialization, Input Validation;
  OWASP Top 10 2021 (A01/A03/A04/A08/A10).
- MITRE CWE-89/79/78/22/918/502/501/94/611/601/943/90/330/338; OpenSSF Secure-Coding Guide for
  Python (CWE-501 Trust Boundary Violation).
- Python docs: `subprocess`, `os`, `pickle`, `marshal`, `xml` (security warnings), `asyncio-subprocess`.
- Framework security docs: Flask/Jinja2 autoescaping, Django (`mark_safe`, `extra()`/`raw()`,
  `url_has_allowed_host_and_scheme`, session serializers), SQLAlchemy `text()`/`exec_driver_sql`,
  FastAPI/Starlette responses & SessionMiddleware.
- Tooling/vuln DBs: Semgrep cheat sheets (Python command injection, Flask/Django XSS,
  insecure deserialization), CodeQL Python query help (SSRF, XXE), `defusedxml` docs,
  PyMongo/PyYAML/lxml/PyTorch security notes, PayloadsAllTheThings (SSTI/Deserialization).
- Relevant CVEs/classes: Zip Slip (tarfile), PyYAML `load` RCE, PyTorch `torch.load` pickle RCE
  (CVE-2025-32434 / weights_only default change), Django `extra()`/`raw()` SQLi advisories.
