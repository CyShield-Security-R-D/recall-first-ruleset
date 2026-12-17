# Go SAST Detection Knowledge Base (DKB)

**Scope:** Go source taint-analysis rules for the vygl-rules project.
**Priority:** RECALL. The sink inventory must be exhaustive enough that detection
rules miss no method/wrapper/driver/framework variant. Precision is recovered with
the `sanitizers` and `fp_traps` lists, not by shrinking sink coverage.

This document is the human-readable companion to `go.yaml` (machine-readable,
consumed by rule work). Where the two disagree, `go.yaml` is authoritative for the
literal sink/source strings.

## How to read this

For each vulnerability class:
- **Sinks** — the dangerous call that, given tainted input, realises the bug. Go has
  no method overloading, so each method is a distinct signature. `(*pkg.Type).Method`
  means a call on a value of that receiver (or any value implementing the same
  interface, e.g. anything embedding `*sql.DB`).
- **Sources** — where untrusted data enters. The Go web source set is shared across
  classes (`net/http` `r.URL.Query()/FormValue/Header/Cookie/Body`, gin `c.Query`,
  echo `c.QueryParam`, fiber `c.Query`, chi `URLParam`, gorilla `mux.Vars`, etc.), so
  it is repeated per class for self-contained rule authoring.
- **Sanitizers** — calls/patterns that neutralise taint and should cut a finding.
- **FP traps** — patterns that *look* like the sink but are safe; encode as
  `pattern-not` / `pattern-sanitizers`.

### The single most important Go nuance

Unlike Java JDBC, **the same Go method is both the safe and the unsafe API.**
`db.Query("SELECT * FROM t WHERE id = ?", id)` is safe; `db.Query("SELECT * FROM t
WHERE id = " + id)` and `db.Query(fmt.Sprintf("... %s", id))` are injectable. The
detector must key on **tainted data reaching the *query/command/path string
argument* via concatenation / `fmt.Sprintf` / string templating** — not on the mere
presence of `db.Query`/`exec.Command`. Data passed in the **separate variadic args
slice** (`args ...any` after a constant query) is *not* a sink even when tainted.

Prefer `mode: taint` rules. Reserve single-pattern rules for "dangerous API present"
checks (e.g. `template.HTML(`, `gob.NewDecoder`, `d.Strict = false`, `sh -c`).

gosec rule IDs are cited per class for triage parity (the project benchmarks against
gosec); the legacy `G2xx` AST rules and the newer `G7xx` SSA-taint rules are both noted.

---

## CWE-89 — SQL Injection (A03:2021 Injection) · gosec G201/G202/G701

**Coverage themes (recall-critical):**
- **`database/sql` stdlib:** every query method on `*sql.DB`, `*sql.Tx`, `*sql.Conn`,
  `*sql.Stmt` — `Query`, `QueryContext`, `QueryRow`, `QueryRowContext`, `Exec`,
  `ExecContext`, `Prepare`, `PrepareContext`. A `Prepare`d statement is only safe when
  the **query string is constant**; concatenating into the `Prepare` argument is still
  injectable (the surviving `?` bindings do nothing).
- **`sqlx`:** embeds `*sql.DB` and adds `Get`, `Select`, `Queryx`, `QueryRowx`,
  `MustExec`, plus the named-binding `NamedQuery`/`NamedExec` (`:name`). Same rule: safe
  with constant query, injectable when the query string is concatenated. `sqlx.In`
  expands value lists safely but **not** identifiers.
- **GORM (highest-volume Go ORM):** `Raw`/`Exec` are the primary raw-SQL sinks. The
  clause methods `Where`/`Or`/`Not`/`Having`/`Select`/`Distinct`/`Joins`/`InnerJoins`
  take a string condition that is injectable when concatenated. **`Order`, `Group`,
  `Table`, `Pluck` have *no* placeholder support** — they are classic injection points.
  Inline string conditions on `First`/`Last`/`Take`/`Find`/`Delete`/`FirstOrCreate` are
  also sinks. `gorm.Expr` / `clause.Expr{SQL:...}` are raw escape hatches.
- **Other ORMs/drivers:** `pgx` (`$1` placeholders — injectable if SQL concatenated),
  `go-pg`, `bun.NewRaw`, `ent` `sql.Raw`, `beego/orm.Raw`, `xorm.SQL`, `sqlboiler
  queries.Raw`, `squirrel.Expr`.
- **NoSQL (folded into the injection family):** mongo-driver `bson` built from raw user
  JSON, `$where` with user JS; Elasticsearch `RawStringQuery`.

**Sanitizers:** constant query + placeholders (`?`, `$1`, `:name`/`@name`) with args
passed separately; GORM map/struct conditions (auto-parameterized) and `sql.Named`;
`strconv.Atoi/ParseInt` forcing a numeric token; allowlist switch/map for
un-parameterizable identifiers; `pq.QuoteIdentifier` / `pgx.Identifier{}.Sanitize()`.

**FP traps:** literal SQL strings; `fmt.Sprintf` over only constants/typed-numerics;
the variadic args slice (not a sink); GORM struct/map conditions.

---

## CWE-79 — Cross-Site Scripting (A03:2021 Injection) · gosec G203/G704

**Go's safety model is autoescaping-by-default — *if* you use `html/template`.** The
sinks are the ways to *bypass or sidestep* that:
- **Direct response writes** (no escaping): `w.Write([]byte(...))`, `io.WriteString(w,
  ...)`, `fmt.Fprintf(w, "<html>%s", taint)` when Content-Type is `text/html`.
- **`text/template`** — performs **no** escaping at all. Any HTML emitted from
  `text/template` `Execute`/`ExecuteTemplate` with tainted data is a sink.
- **`html/template` escape-bypass types** — wrapping a value in `template.HTML`,
  `template.JS`, `template.JSStr`, `template.CSS`, `template.URL`, `template.HTMLAttr`,
  or `template.Srcset` tells the engine "trust me, don't escape." `template.HTML(taint)`
  is the #1 Go XSS sink. (`template.URL` doubles as an open-redirect/SSRF feeder.)
- **Template parsed from tainted text** — `html/template.New().Parse(taint)` is template
  injection that yields XSS.
- **Framework helpers** that write raw HTML: gin `c.Data`/`c.String`(html)/`c.HTML` with
  a `template.HTML` field; echo `c.HTML`/`c.HTMLBlob`; fiber `c.SendString`/`c.Type("html")`;
  beego `WriteString`. Markdown renderers (blackfriday/gomarkdown) without `bluemonday`.

**Sanitizers:** `html/template` with plain `string` values (contextual autoescaping ON);
`bluemonday` `UGCPolicy`/`StrictPolicy`; `google/safehtml`; `html.EscapeString` (text-node
context only — *not* sufficient for attribute/JS/URL contexts); JSON/plain Content-Type.

**FP traps:** `html/template` with plain strings (already escaped — do **not** flag);
`template.HTML` over a constant or `bluemonday`-sanitized value; `c.JSON`/`c.XML`
(encoders escape); responses with `application/json`/`text/plain`.

---

## CWE-78 — OS Command Injection (A03:2021 Injection) · gosec G204/G702

**Two mechanics, both must be covered:**
1. **Shell-interpreter pattern (true command injection):** `exec.Command("sh", "-c",
   taint)` / `("bash","-c",...)` / `("cmd","/C",...)` / `("powershell","-Command",...)`.
   The shell tokenizes and interprets metacharacters (`;`, `|`, `` ` ``, `$()`), so any
   tainted text in the `-c` string runs arbitrary commands. Frequently
   `exec.Command("sh","-c", fmt.Sprintf(...))`.
2. **Tainted binary name:** `exec.Command(taint, ...)` lets the attacker choose the
   binary executed. Even without a shell this is RCE.

**Sinks:** `exec.Command` / `exec.CommandContext`; the `*exec.Cmd` executors
`Run`/`Start`/`Output`/`CombinedOutput`; a `exec.Cmd{Path,Args}` struct literal then run;
low-level `syscall.Exec`/`ForkExec`/`StartProcess` and `os.StartProcess`; library
wrappers (`go-cmd/cmd`, `bitfield/script.Exec`, go-sh, shellwords-parsed strings).

**Sanitizers:** `exec.Command(<constant binary>, taint-as-separate-args...)` **without a
shell** (no metacharacter interpretation); strict allowlist of binaries/subcommands;
numeric/enum validation of args.

**FP traps:** constant binary + constant args; tainted data as a discrete arg to a fixed
binary (not via `sh -c`) — not shell-injectable, though still *argument injection* if the
target binary interprets flags (`tar`, `find -exec`, `git`); flag at lower severity.
Binary chosen from an allowlist returning constants.

---

## CWE-22 — Path Traversal / File Inclusion (A01:2021) · gosec G304/G305/G703

**Sinks span four families:**
- **File ops:** `os.Open`/`OpenFile`/`Create`/`ReadFile`/`WriteFile`/`Stat`/`Remove`/
  `RemoveAll`/`Rename`/`Mkdir`/`MkdirAll`/`Symlink`/`Chmod`… with a tainted path;
  deprecated `ioutil.ReadFile`/`WriteFile`/`ReadDir`; `os.DirFS`/`fs.ReadFile`.
- **HTTP file serving:** `http.ServeFile(w, r, taint)` (especially with raw
  `r.URL.Path`), `http.FileServer(http.Dir(root))` without `StripPrefix`; framework
  helpers gin `c.File`/`c.FileAttachment`/`router.Static`, echo `c.File`/`c.Attachment`/
  `e.Static`, fiber `c.SendFile`/`c.Download`/`app.Static`.
- **Archive extraction (Zip Slip / Tar Slip):** `filepath.Join(dest, f.Name)` where the
  zip/tar entry name contains `../`, then `os.Create`/`io.Copy`. Tar adds symlink
  escapes. Cover `archive/zip`, `archive/tar`, `mholt/archiver`.
- **Template paths:** `template.ParseFiles/ParseGlob(taint)` (file disclosure).

**Critical nuance:** `filepath.Clean`/`filepath.Join` do **not** by themselves stop
traversal — `../` can still escape the intended root, and gosec's G304 is known to both
false-positive on `Join` *and* miss multi-line cleans. The real fixes (Go-version-gated):
- `filepath.IsLocal(p)` (Go 1.20+) — reject if `false` before joining.
- `filepath.Localize(p)` (Go 1.23+) — convert to a safe local path or error.
- **`os.Root` + `(*os.Root).Open/Create`** (Go 1.24+) — traversal-resistant by
  construction, confined to a root dir (the recommended modern fix).
- Manual: cleaned-absolute-path prefix check (`strings.HasPrefix(cleaned, base)`), or
  `filepath.Base(name)` when only a basename is expected, or filename allowlist.

**FP traps:** `filepath.Base(name)` used; `os.Root`-confined ops; constant/`embed` paths;
allowlisted names. (But do **not** treat bare `filepath.Join`/`Clean` as a sufficient
sanitizer — require a containment/IsLocal/Root check.)

---

## CWE-918 — Server-Side Request Forgery (A10:2021) · gosec G107/G705

**Sinks:**
- **`net/http` client:** `http.Get`/`Head`/`Post`/`PostForm`(taint url),
  `http.NewRequest(method, taint, body)` → `client.Do`, `(*http.Client).Get/Do`,
  `http.DefaultClient.Do`.
- **Low-level dial:** `net.Dial`/`DialTimeout`/`(*net.Dialer).DialContext`,
  `net.DialTCP/UDP/IP/Unix`, `tls.Dial` with a tainted address; `url.Parse(taint)` fed
  into any of these (host swap / scheme abuse).
- **Client libraries:** resty, hashicorp `go-retryablehttp`, sling, gorequest,
  grequests, `imroc/req`, `fasthttp.Get`/`(*fasthttp.Client).Do`.
- **Surfaces:** webhook/callback URLs, image/file proxies, OAuth/OIDC discovery & SAML
  metadata URLs, `websocket.Dial`/`grpc.Dial` targets from user input.

**Sanitizers:** host/domain allowlist (exact match after `url.Parse`); resolve the
hostname and reject private/loopback/link-local/cloud-metadata ranges
(`169.254.169.254`, `127/8`, `10/8`, `172.16/12`, `192.168/16`, `::1`, `fc00::/7`) — a
custom `net.Dialer.Control` hook checking the *dialed IP* defeats DNS rebinding
(`daenney/ssrf`); disable redirects via `Client.CheckRedirect` →
`http.ErrUseLastResponse`; force scheme+host and only let the user control the path.

**FP traps:** constant URL or fixed base + allowlisted path; host from trusted config/env;
hardcoded internal target with no user-controlled host/scheme.

---

## CWE-502 — Insecure Deserialization (A08:2021) · gosec G708

**Sinks by format:**
- **`encoding/gob`** — `gob.NewDecoder(untrusted).Decode(&v)`, `DecodeValue`; `gob.Register`
  of attacker-influenced types. Type confusion + DoS.
- **YAML** — `gopkg.in/yaml.v2`/`v3` `Unmarshal`/`UnmarshalStrict`, `(*yaml.Decoder).Decode`,
  `ghodss/yaml`, `sigs.k8s.io/yaml`, `goccy/go-yaml` over untrusted input (DoS, history of
  crashes — e.g. CVE-2022-28948).
- **JSON into dynamic targets** — `json.Unmarshal(untrusted, &v)` / `json.NewDecoder(r.Body).
  Decode(&v)` where `v` is `interface{}`/polymorphic or has side-effecting `UnmarshalJSON`;
  `mapstructure.Decode` with hooks.
- **XML** — `xml.Unmarshal`/`(*xml.Decoder).Decode` over untrusted input (DoS / type
  confusion; see XXE note below).
- **Binary** — msgpack (`vmihailenco/msgpack`, `ugorji/go/codec`), cbor (`fxamacker/cbor`,
  ugorji), PHP-serialize (`elliotchance/phpserialize`), `asn1.Unmarshal`.
- **proto** — generally safe, but `Any` fields resolved to attacker-chosen types are a risk.

**Sanitizers:** decode into a **concrete fixed struct** (not `interface{}`);
`Decoder.DisallowUnknownFields()` + size caps (`http.MaxBytesReader`/`io.LimitReader`);
schema/type allowlist; HMAC-signed payloads verified before decode; prefer JSON-into-struct
over gob/YAML for untrusted data.

**FP traps:** decode into a closed-field struct; trusted/signed input; typed
`json.Unmarshal` without side-effecting `UnmarshalJSON`.

---

## CWE-501 — Trust Boundary Violation (A04/A05) · **NO existing rule — known recall gap**

**The bug:** request data (params/headers/cookies/body) is written into the server-side
**session** (or a signed/encrypted "session" cookie) **without validation**, then later
read back and *trusted* for identity/role/authorization. The unvalidated value crosses
from the low-trust request boundary into the high-trust session store.

**Detect:** a request **source** flowing into a **session set** sink with no validator
between them. (Optionally mirror the read side: session read → privileged decision.)

**Session set sinks across the Go ecosystem:**
- **gorilla/sessions:** `session.Values[key] = taint`, `session.AddFlash(taint)`, then
  `(*CookieStore/FilesystemStore).Save`; `securecookie.Encode(name, taintStruct)`.
- **gin-contrib/sessions:** `sessions.Default(c).Set(key, c.Query/PostForm/GetHeader(...))`
  then `Save()`.
- **echo** (gorilla wrapper) `sess.Values[k] = taint`; **fiber** `sess.Set(k, taint)` +
  `Save()`; **beego** `c.SetSession(name, taint)`; **scs** (`alexedwards/scs`)
  `sessionManager.Put(ctx, key, taint)`.
- **Raw cookie-as-identity:** `http.SetCookie(w, &http.Cookie{Value: taint})` trusted on
  read; JWT/PASETO claims populated from unvalidated request data.

**Sources:** the standard web set (`r.FormValue`, `c.Query`, `c.Param`, headers, cookies,
body decode).

**Sanitizers (cut the finding):** a validator/normalizer between source and `Set` —
allowlist/enum `switch`, `strconv` parse to a typed value, `regexp.MatchString`,
length/range check; OR mapping the request input through a server-side lookup so the
stored value is **server-authored**, not raw request data; OR storing only an opaque
server-issued ID/role derived after authentication.

**FP traps:** server-derived values (authenticated user ID from DB, randomly generated
CSRF token); request value that passes an explicit validator before `Set`; values only
echoed back for display (low impact) vs used for authz (high impact); framework session
bookkeeping (session-ID rotation).

---

## Go-specific high-value extras

### CWE-601 — Open Redirect (A01:2021) · gosec G707
Sinks: `http.Redirect(w, r, taint, code)`, `w.Header().Set("Location", taint)` + 3xx, gin
`c.Redirect`, echo `c.Redirect`, fiber `c.Redirect`/`c.Location`, beego `c.Redirect`,
`template.URL(taint)` in an href. Hot params: `?next=`/`?url=`/`?returnTo=`/`?redirect=`,
`Referer`. Sanitizers: allowlist/named-route map; require a single leading `/` and reject
`//`, scheme, and any host (`HasPrefix(p,"/") && !HasPrefix(p,"//") && !Contains(p,":")`),
or `url.Parse` then require empty `Host`. FP: constant/relative target; validated/forced-relative.

### CWE-94 — SSTI / Template Injection · gosec G203
Sinks: `text/template`/`html/template` `New().Parse(taint)`/`ParseFiles`/`ParseGlob`/`ParseFS`
with attacker-controlled **template text** (not data); third-party engines `CloudyKit/jet`,
`flosch/pongo2`, `valyala/quicktemplate`, `aymerick/raymond` `FromString`/`Parse(taint)`;
`yaegi.Eval`. Sanitizer: load templates only from constants/`embed.FS`, pass user data as
the data map (`.`), never as the template body. FP: constant/embed template text with a
user-controlled data map.

### CWE-611 — XXE / XML
**Go's `encoding/xml` does NOT resolve external entities or DTDs by default**, so classic
XXE is largely *not* exploitable with the stdlib — treat plain `xml.Unmarshal`/`Decoder`
with defaults as an FP. Real risks: C-backed parsers (`lestrrat-go/libxml2` with
`XML_PARSE_NOENT`/DTD load on), `(*xml.Decoder)` with `Strict=false` + a custom entity map
from input, billion-laughs DoS, and SAML/SOAP libs (`crewjam/saml`, `russellhaering/gosaml2`)
parsing untrusted assertions. Sanitizer: stdlib defaults; reject `DOCTYPE`/DTD.

### CWE-117 — Log Injection · gosec G709
Sinks: `log.Printf`/`Println`/`(*log.Logger).Printf`, `fmt.Fprintf(logWriter, ...)`, and
unstructured zap/zerolog/logrus messages built from raw user input containing CR/LF (forged
log lines, log forging). Sanitizer: strip/replace CR/LF before logging; structured logging
with fields (`slog.String`) that encode values. FP: structured/JSON logging (newlines escaped).

### CWE-90 — LDAP Injection
Sinks: `go-ldap/ldap` `(*Conn).Search` with a `Filter` built via `fmt.Sprintf`/concatenation;
`ldap.NewSearchRequest(..., concatenatedFilter, ...)`. Sanitizer: `ldap.EscapeFilter(value)`
on every user-supplied filter component (DN escaping for DN components).

### CWE-74 — Other injection (NoSQL / header-CRLF / SMTP) · gosec G710
Mongo `$where` with user JS and `bson` from raw user JSON (NoSQL injection); header/CRLF
injection via custom response writers (stdlib `net/http` rejects CRLF in header values, so
the default path is an FP); `net/smtp.SendMail` with tainted recipients/headers (SMTP
injection). Sanitizer: typed `bson.M` with parameterized values and reject `$where`; validate
header values; rely on stdlib CRLF rejection.

---

## Sources

- [Go: Avoiding SQL injection risk](https://go.dev/doc/database/sql-injection)
- [securego.io — G201/G202 SQL](https://securego.io/docs/rules/g201-g202.html), [G107 SSRF](https://securego.io/docs/rules/g107.html), [G304 file path](https://securego.io/docs/rules/g304.html)
- [gosec repo (rule families G1xx–G7xx, taint analysis)](https://github.com/securego/gosec)
- [GORM Security docs (Raw/Exec/Where/Order/Group/Table injection)](https://gorm.io/docs/security.html)
- [Semgrep — XSS in Go](https://semgrep.dev/docs/cheat-sheets/go-xss), [Command Injection in Go](https://semgrep.dev/docs/cheat-sheets/go-command-injection)
- [Go blog — Traversal-resistant file APIs (IsLocal, Localize, os.Root)](https://go.dev/blog/osroot)
- [google/safehtml](https://github.com/google/safehtml), [bluemonday](https://github.com/microcosm-cc/bluemonday)
- [CodeQL — Uncontrolled data used in network request (SSRF)](https://codeql.github.com/codeql-query-help/go/go-request-forgery/)
- [daenney/ssrf — SSRF protection in Go](https://github.com/daenney/ssrf)
- [CWE-501 Trust Boundary Violation](https://cwe.mitre.org/data/definitions/501.html), [CWE-502 Deserialization](https://cwe.mitre.org/data/definitions/502.html), [CWE-601 Open Redirect](https://cwe.mitre.org/data/definitions/601.html)
- [gorilla/sessions](https://pkg.go.dev/github.com/gorilla/sessions), [gin-contrib/sessions](https://pkg.go.dev/github.com/gin-contrib/sessions)
- [pkg.go.dev — os/exec](https://pkg.go.dev/os/exec)
- CVE-2022-28948 (gopkg.in/yaml.v3 deserialization crash)
