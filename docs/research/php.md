# PHP SAST Detection Knowledge Base (DKB)

**Scope:** PHP source taint-analysis rules for the vygl-rules project.
**Priority:** RECALL. The sink inventory must be exhaustive enough that detection
rules miss no variant/alias/wrapper/framework form. Precision is recovered with the
`sanitizers` and `fp_traps` lists, not by shrinking sink coverage.

This document is the human-readable companion to `php.yaml` (machine-readable,
consumed by rule work). Where the two disagree, `php.yaml` is authoritative for the
literal sink/source strings.

## How to read this

For each vulnerability class:
- **Sinks** — the dangerous call/assignment that, given tainted input, realises the
  bug. Listed exhaustively (every alias, every common framework).
- **Sources** — where untrusted data enters. The PHP web source set is largely shared
  across classes (`$_GET/$_POST/$_REQUEST/$_COOKIE/$_SERVER`, `php://input`, and the
  framework request objects), so it is repeated per class for self-contained rule
  authoring.
- **Sanitizers** — calls/patterns that neutralise taint and should cut a finding.
- **FP traps** — patterns that *look* like the sink but are safe; encode these as
  `pattern-not` / `pattern-sanitizers` to hold precision.

### PHP-specific gotchas that affect every rule

- **Function names are case-insensitive.** `SYSTEM($x)`, `System($x)`, `system($x)`
  are the same call — match case-insensitively.
- **Indirection.** `$fn($x)` (variable functions), `call_user_func("system",$x)`,
  `array_map("system",$arr)`, and variable-variables can reach any sink. High-recall
  rules should consider the dynamic-callable path (see CWE-94).
- **Array-typed inputs.** `?u[$ne]=1` arrives as a PHP array `['$ne'=>1]` — the basis
  of Mongo operator injection (CWE-943) and some type-confusion bugs.
- **Stream wrappers.** A tainted *scheme* (`php://`, `phar://`, `data://`, `file://`,
  `gopher://`) silently changes the meaning of file/HTTP sinks — widening Path
  Traversal into LFI/RFI/source-disclosure (CWE-22), SSRF into file-read (CWE-918),
  and turning any filesystem call on a `phar://` path into deserialization (CWE-502).
- **"prepare()" is not magic.** A `PDO::prepare`/`mysqli::prepare`/Doctrine `prepare`
  whose **query string was concatenated** is still injectable; the surviving `?`/`:name`
  bindings do nothing. Detect interpolation *into the query argument*, not the mere
  presence of `prepare`.

Prefer `mode: taint` rules (sources + sinks + sanitizers). Reserve single-pattern
rules for "dangerous API present" / misconfiguration (`eval`, `unserialize` on raw
input, `LIBXML_NOENT`, `allow_url_include`, Twig `autoescape:false`).

---

## CWE-89 — SQL Injection (A03:2021 Injection)

**Coverage themes (recall-critical):**
- **Driver layer:** `mysqli_query / real_query / multi_query` (+ OO `mysqli::*`),
  `PDO::query/exec/prepare`, `pg_query / pg_send_query / pg_exec`, `SQLite3::query/
  querySingle/exec/prepare`, `sqlsrv_query`, `oci_parse`, plus legacy `mysql_query`.
- **The prepare() nuance** (above): flag concatenation into the query-string argument
  even when `prepare()`/`executeQuery()` is used.
- **Laravel raw escapes** — the dominant recall surface because the builder is safe by
  default: `DB::select/statement/insert/update/delete/unprepared/raw`, and the fluent
  `whereRaw / orWhereRaw / havingRaw / selectRaw / orderByRaw / groupByRaw / fromRaw`,
  plus tainted **column/identifier** names (not bindable).
- **Doctrine:** `Connection::executeQuery/executeStatement/query/exec/prepare/fetch*`
  with concatenated SQL; `EntityManager::createQuery` (DQL injection), `createNativeQuery`,
  and QueryBuilder `where/andWhere` built by interpolation instead of `setParameter`.
- **CodeIgniter:** `$this->db->query`, `simple_query`, and the escaping-disabled 3rd
  arg `where($s, NULL, FALSE)` / `orderBy($c,$d,FALSE)`.
- **Yii / CakePHP / Zend / Phalcon:** raw `createCommand`, raw string `where`, PHQL.
- **WordPress:** `$wpdb->query/get_results/get_row/get_col/get_var` without — or with
  **misused** — `$wpdb->prepare` (unquoted `%s`, double-quoting, surrounding concat).

**Sanitizers:** placeholders with **constant SQL text** (PDO `bindValue`/`execute([...])`,
mysqli `bind_param`, `pg_query_params`, `sqlsrv_query` with `?`), Eloquent/Doctrine/CakePHP
fluent bindings, `$wpdb->prepare` used correctly, identifier **allowlists** for the
un-bindable tokens (table/column/`ORDER BY`/direction), integer casting of numeric tokens.
`mysqli_real_escape_string`/`PDO::quote` are last-resort only.

**FP traps:** constant-text prepared statements; auto-parameterized fluent builders;
integer-cast `LIMIT`/`OFFSET`; allowlisted identifiers; SQL-looking strings never executed.

---

## CWE-79 — Cross-Site Scripting (A03:2021 Injection)

**Coverage themes:**
- **Raw output constructs:** `echo`, `print`, `printf/vprintf`, `<?= ?>`, heredoc/nowdoc
  with interpolation, `die($html)`/`exit($html)`, `print_r/var_dump` into HTML.
- **Template "unescaped" escapes** (the precision-critical recall set — autoescape is
  usually ON):
  - Twig `{{ x|raw }}`, `{% autoescape false %}`, `new Environment(autoescape:false)`,
    and `|e()` used in the **wrong context**.
  - Blade `{!! $x !!}` (vs the safe `{{ $x }}`).
  - Smarty `{$x nofilter}` / `$smarty->escape_html=false`.
  - Mustache/Plates triple-stache `{{{ }}}`.
  - Laravel `new HtmlString($x)` / `->toHtmlString()`.
- **Context confusion:** `htmlspecialchars` is **not** sufficient inside `<script>`,
  event-handler attributes (`onclick=`), `href/src` (`javascript:`), or unquoted
  attributes. `json_encode` into a `<script>` needs `JSON_HEX_TAG|JSON_HEX_AMP|
  JSON_HEX_APOS|JSON_HEX_QUOT`.
- **WordPress:** the dominant pattern is **missing** `esc_html/esc_attr/esc_url/esc_js/
  wp_kses`; also `add_query_arg`/`remove_query_arg` output without `esc_url`.
- **Stored XSS:** a dedicated rule variant must treat **DB reads** as sources.

**Sanitizers:** `htmlspecialchars($x, ENT_QUOTES|ENT_HTML5, 'UTF-8')`, `htmlentities`,
Blade/Twig default escaping, Laravel `e()`, WordPress `esc_*`/`wp_kses*`/`sanitize_text_field`,
`json_encode` with `JSON_HEX_*` for script context, `HTMLPurifier` for rich text.

**FP traps:** default-escaped Twig/Blade `{{ }}`; `htmlspecialchars` right before echo;
numeric-cast output; `esc_*`-wrapped WP output; values written only to logs/files.

---

## CWE-78 — OS Command Injection (A03:2021 Injection)

**Coverage themes:** every shelling function routes through `/bin/sh -c`, so any
interpolated input is injectable — `exec`, `shell_exec`, `system`, `passthru`,
`` `backticks` ``, `popen`, `proc_open` (string form), plus `pcntl_exec` (no shell but
tainted path/args = RCE/arg-injection), `ssh2_exec`, and **`mail()`'s 5th
`additional_params`** (sendmail `-X`/`-C` -> file write/RCE). Framework wrappers:
**Symfony `Process::fromShellCommandline($s)`** and string-form `new Process($s)`,
**Laravel `Process::run('cmd '.$x)`**. Don't forget indirection: `call_user_func('system',$x)`,
`$fn($x)`, `array_map('system',...)`.

**Sanitizers:** `escapeshellarg($x)` around **each** argument; Symfony/`proc_open`
**array** command form (no shell); command **allowlist**. Note `escapeshellcmd` is
**weaker** and frequently misused — flag it as insufficient on its own; and even
`escapeshellarg` does not stop **argument injection** when the tainted value becomes an
option flag (a filename starting with `-`).

**FP traps:** `escapeshellarg` on every interpolated arg; array-form Process/proc_open;
constant command strings; allowlisted command; command-like strings only logged.

---

## CWE-22 — Path Traversal / LFI (A01:2021 Broken Access Control)

**Coverage themes — two impact tiers:**
- **`include`/`require`(`_once`) with taint = LFI -> RCE** (and **RFI** if
  `allow_url_include`; `data://`/`php://filter` chains). Highest severity.
- **Read/write/open/mutate:** `fopen`, `file_get_contents`, `file_put_contents`, `file`,
  `readfile`, `fpassthru`, `SplFileObject`, `highlight_file/show_source`, `parse_ini_file`,
  `unlink`, `rename`, `copy`, `move_uploaded_file`, `mkdir/rmdir`, `symlink/link`,
  `opendir/scandir/glob`, GD/`getimagesize`, `ZipArchive::open`, etc.
- **Stream wrappers widen impact massively:** `php://filter` (source disclosure / RCE
  via `convert.*`/`iconv` chains), `phar://` (triggers deserialization — cross-link
  CWE-502), `data://`/`expect://`/`zip://`. Treat any tainted value that could control
  the scheme as critical.
- **Framework file responses & template path traversal:** Laravel `Storage::get`,
  `response()->download`, Symfony `BinaryFileResponse`, and **dynamic Blade `@include($var)`
  / Twig `{% include var %}`** (template-name traversal), WordPress `?page=../../` includes.

**Sanitizers:** `realpath()` **then** verify `str_starts_with($resolved, $baseDir)`
(canonicalize + containment); id->path **allowlist**; strict charset allowlist regex;
`basename()` + forced extension + pinned dir. **`basename()` alone is weak** — require it
combined with allowlist/extension pinning to clear a finding.

**FP traps:** constant paths; realpath-containment confirmed; allowlist-resolved names.
(`basename()` by itself does **not** auto-clear.)

---

## CWE-918 — Server-Side Request Forgery (A10:2021 SSRF)

**Coverage themes — three sink families:**
1. **cURL:** URL set via `curl_setopt(CURLOPT_URL)` / `curl_init($url)` / `curl_setopt_array`,
   fired by `curl_exec`/`curl_multi_exec`.
2. **Stream/file functions** (need `allow_url_fopen`): `file_get_contents`, `fopen`,
   `readfile`, `file`, `get_headers`, `copy`, `stream_socket_client`, context + URL.
3. **Sockets + HTTP client libs:** `fsockopen`/`pfsockopen`/`stream_socket_client`/
   `socket_connect`; **Guzzle** `Client::request/get/post`, **Symfony HttpClient**, **Laravel
   `Http::get/post`**, **WordPress `wp_remote_*`** (prefer `wp_safe_remote_*`); plus
   `SoapClient`, `simplexml_load_file`, `DOMDocument::load` with URLs.

**Sanitizers:** host **allowlist** (parse_url then exact match — not substring/regex on
the raw URL); **scheme allowlist** (http/https only — block `file://`/`gopher://`/`dict://`/
`php://`/`data://`); resolve DNS and **reject private/link-local IPs** (RFC1918, 127/8,
`169.254.169.254` cloud metadata, `::1`, `fc00::/7`) and **re-check after redirects**
(DNS rebinding); disable redirect following; egress proxy/segmentation.

**FP traps:** constant/config URL; validated against allowlist; scheme + resolved-IP
checks present; static base URL + sanitized path segment.

---

## CWE-502 — Insecure Deserialization / PHP Object Injection (A08:2021)

**Coverage themes:**
- **`unserialize($data)`** on attacker data = PHP Object Injection: arbitrary class
  instantiation triggering magic methods (`__wakeup`, `__destruct`, `__toString`,
  `__call`) chained into POP gadgets (RCE/file-write/SQLi).
- **PHAR deserialization (the high-recall, non-obvious vector):** ANY filesystem function
  on a `phar://` path unserializes the archive **metadata** — `file_exists`,
  `file_get_contents`, `file_put_contents`, `fopen`, `copy`, `rename`, `unlink`,
  `include`, `getimagesize`, `md5_file`, `stat`, … So a tainted path that could carry the
  `phar://` scheme is a deserialization sink **even without `unserialize()` in the code**.
- **YAML object tags:** `yaml_parse`/`yaml_parse_file`, Symfony `Yaml::parse(..., PARSE_OBJECT)`.
- **Laravel encrypted-cookie POP** (needs leaked `APP_KEY`); **WordPress `maybe_unserialize`**;
  `igbinary_unserialize`/`msgpack_unpack` on tainted data.

**Sanitizers:** use `json_decode` (no object instantiation); `unserialize($data,
['allowed_classes'=>false])` (blocks all objects) or a strict class allowlist;
HMAC/signature-verify before deserialize; reject `phar://`; Symfony `Yaml::parse` without
object flags.

**FP traps:** `json_decode`; `allowed_classes=false`/allowlist; HMAC-verified blobs;
provably-constant/trusted input.

---

## CWE-501 — Trust Boundary Violation (A04:2021 Insecure Design) — RECALL GAP, ZERO RULES

**The pattern is an ASSIGNMENT, not a call:** untrusted request data flows **directly**
into the session store without crossing a validation/canonicalization step.

**Sinks:**
- Native: `$_SESSION['k'] = $_GET[...]/$_POST[...]/$_REQUEST[...]/$_COOKIE[...]`,
  `$_SESSION['k'] = $_SERVER['HTTP_*'/'REQUEST_URI'/...]`,
  `$_SESSION['k'] = file_get_contents('php://input')`, bulk `$_SESSION = <request array>`,
  legacy `session_register()`.
- Frameworks: Laravel `session()->put / $request->session()->put / session([...]) / flash`
  with raw input; Symfony `$session->set($k, $request->...->get(...))`; CodeIgniter
  `set_userdata`; Yii `session->set`; CakePHP `session->write`; PSR-15 session middleware
  `->set($k, $requestInput)`.

**Sources:** `$_GET/$_POST/$_REQUEST/$_COOKIE`, `$_SERVER` `HTTP_*`/`REQUEST_URI`/
`HTTP_X_FORWARDED_FOR`/spoofable `REMOTE_ADDR`, `php://input`, `$_FILES` metadata, and the
framework request accessors.

**Sanitizers:** validate/canonicalize **before** storing — type cast (`(int)`/`(bool)`/
`filter_var` with `FILTER_VALIDATE_*`), allowlist (`in_array($v,$allowed,true)`/strict
`preg_match`), or — best — replace the client value with a **server-derived/looked-up**
trusted value (e.g. store `Auth::id()`, not a client-claimed `user_id`/`role`/`is_admin`).

**FP traps:** value validated/cast/allowlisted before the session assignment; storing a
server-derived value (auth id, server-generated CSRF token); framework storing its own
auth/CSRF state.

**Why it matters:** session data is later **trusted** by downstream code — client-supplied
`role`/`is_admin`/`user_id`/`permissions`/`authenticated` flags written straight to
`$_SESSION` are privilege escalation (HIGH severity). It also carries **second-order**
stored XSS/SQLi payloads once read back. Detection = taint from request sources reaching a
`$_SESSION['x'] = ...` assignment or a framework session-write, with no intervening
validation.

---

## PHP-specific high-value classes (secondary coverage)

### CWE-94 — Code Injection (eval / dynamic code) & SSTI (A03:2021)
- **Direct RCE:** `eval`, `assert(string)` (PHP <8), `create_function` (removed PHP 8),
  `preg_replace('/.../e', ...)` (the `/e` modifier, removed 7.0 but still seen),
  `mb_ereg_replace` with `e`.
- **Dynamic callables (easily missed):** variable functions `$fn($x)`, `call_user_func[_array]`,
  `array_map/usort` with tainted callable, **dynamic instantiation `new $class`**, dynamic
  method dispatch `$obj->$method()`, Reflection invoke, `register_shutdown_function`/
  `set_error_handler` with tainted callable.
- **SSTI** = the framework face: occurs only when the user controls the **template string**
  — Twig `createTemplate($user)`/`twig_template_from_string`, Smarty `'string:'`/`'eval:'`
  resources and `{php}`, `Blade::render($user)`. Supplying mere data to a **fixed** template
  is safe.
- **Sanitizers:** remove the dynamic-code path; callable allowlist; render only fixed
  templates with user data passed as escaped variables; Twig SandboxExtension.
- **FP traps:** constant/allowlisted callable; allowlisted template name; `preg_replace`
  **without** `/e`.

### CWE-943 — NoSQL Injection (MongoDB) (A03:2021)
- PHP's array-parsing of query strings (`?u[$ne]=1` -> `['$ne'=>1]`) makes Mongo operator
  injection trivial. Sinks: `MongoDB\Collection::find/findOne/updateMany/aggregate`,
  `MongoDB\Driver\Query`, `$where` with user JS, legacy `MongoCollection::find`, Laravel
  `jenssegers/mongodb` raw `where`, Doctrine ODM query builder with raw arrays.
- **Sanitizers:** **scalar-cast** inputs (`(string)`/`(int)`) before building the filter;
  `is_array()` rejection of operator payloads; typed query builders; disable `$where` JS.

### CWE-611 — XXE (A05:2021)
- Sinks: `simplexml_load_string/file`, `DOMDocument::loadXML/load` (esp. with
  `LIBXML_NOENT`/`LIBXML_DTDLOAD`), `XMLReader::open/XML`, `xml_parse`, `SimpleXMLElement`,
  `SoapClient`, `XmlEncoder`.
- Modern PHP (8.0+/libxml2 ≥ 2.9) disables external entities by default, so plain loads of
  user XML are **medium/version-dependent**; explicitly passing `LIBXML_NOENT`/`LIBXML_DTDLOAD`
  on untrusted XML is **high**. Sanitizer: `libxml_disable_entity_loader(true)` (older PHP),
  no `NOENT/DTDLOAD` flags, reject `<!DOCTYPE>`/`<!ENTITY>`.

### CWE-601 — Open Redirect (A01:2021)
- Sinks: `header('Location: '.$url)`, `header('Refresh: ...')`, Laravel `redirect()->to/away/
  intended`, Symfony `RedirectResponse`, PSR-7 `withHeader('Location',$url)`, meta/JS refresh,
  WordPress `wp_redirect` (vs `wp_safe_redirect`).
- Watch protocol-relative `//evil.com`, backslash `/\evil.com`, `javascript:`/`data:`.
  Sanitizer: allowlist / force relative paths / `wp_safe_redirect`.

### CWE-1336 — Header & Email Header Injection (A03:2021)
- `header()` (PHP ≥5.1.2 blocks multiple-header injection, but **value-context** injection
  remains), `setcookie/setrawcookie`, and the big PHP-specific one: **`mail()` CRLF in
  `$to`/`$subject`/`$additional_headers`** (-> extra `Bcc`/`From`, spoofing). Sanitizer:
  strip `\r`/`\n`; validate emails with `filter_var(FILTER_VALIDATE_EMAIL)`.

---

## Recall checklist (per-class one-liners)

- **89:** all drivers + every `*Raw`/`raw`/`unprepared`/`DB::raw` Laravel escape +
  Doctrine `executeQuery`/DQL + `$wpdb` missing/misused `prepare`; concatenation **into**
  `prepare()` is still injectable; identifiers need allowlists.
- **79:** every raw-output construct + Twig `|raw`/`autoescape:false` + Blade `{!! !!}` +
  Smarty `nofilter` + context confusion (`<script>`/attrs) + WP missing `esc_*` + stored-XSS
  DB sources.
- **78:** shelling funcs + `proc_open(string)` + `pcntl_exec` + `mail()` 5th param +
  Symfony `fromShellCommandline`/Laravel `Process` string form + indirection; `escapeshellcmd`
  is weak; arg-injection survives `escapeshellarg`.
- **22:** `include/require` (LFI/RFI) **and** all read/write/open file funcs; stream-wrapper
  schemes (`php://filter`, `phar://`, `data://`) widen impact; dynamic template includes;
  `basename()` alone is insufficient.
- **918:** cURL + stream/file funcs + sockets + HTTP client libs (Guzzle/Symfony/Laravel/WP);
  robust defense = scheme+host allowlist + private-IP/metadata block + post-redirect re-check.
- **502:** `unserialize` **and** PHAR-via-filesystem-functions **and** YAML object tags +
  Laravel cookie POP + WP `maybe_unserialize`; safe = `json_decode`/`allowed_classes=false`.
- **501:** request data assigned straight into `$_SESSION`/framework session without
  validation — privilege/second-order risk; sanitize by cast/`filter_var`/allowlist/
  server-derived value. **(currently zero rules — close this gap)**
- **94/943/611/601/1336:** dynamic code + SSTI; Mongo operator injection via array params;
  XXE flag misuse; open-redirect bypasses; `mail()` CRLF header injection.
