# C# / .NET SAST Detection Knowledge Base (DKB)

**Scope:** C#/.NET source taint-analysis rules for the vygl-rules project (covers ASP.NET
Core, classic ASP.NET / WebForms, MVC5, Razor Pages, Blazor, Minimal APIs, and the common
ORMs/drivers).
**Priority:** RECALL. The sink inventory must be exhaustive enough that detection rules miss
no variant/overload/alias/wrapper. Precision is recovered with the `sanitizers` and
`fp_traps` lists, not by shrinking sink coverage.

This document is the human-readable companion to `csharp.yaml` (machine-readable, consumed by
rule work). Where the two disagree, `csharp.yaml` is authoritative for the literal
sink/source/sanitizer strings.

## How to read this

For each vulnerability class:
- **Sinks** — the dangerous call that, given tainted input, realises the bug. Listed
  exhaustively (every overload, every common library). `Type.Method(...)` means *any overload*
  on that type or any assignable type. ADO.NET sinks apply across **all providers**
  (`System.Data.SqlClient`, `Microsoft.Data.SqlClient`, `Npgsql`, `MySql.Data`/`MySqlConnector`,
  `Oracle.ManagedDataAccess`, `System.Data.SQLite`, `System.Data.OleDb`, `System.Data.Odbc`)
  because they share the `DbCommand`/`DbConnection` base types.
- **Sources** — where untrusted data enters. The .NET web source set is largely shared across
  classes (model binding `[FromQuery]`/`[FromRoute]`/`[FromBody]`/`[FromForm]`/`[FromHeader]`,
  `HttpContext.Request.*`, legacy `Request.QueryString`/`Request.Form`), so it is repeated
  deliberately per class for self-contained rule authoring.
- **Sanitizers** — calls/patterns that neutralise taint and should cut a finding.
- **FP traps** — patterns that *look* like the sink but are safe; encode these as
  `pattern-not` / `pattern-not-inside` / `pattern-sanitizers` to hold precision.

Prefer `mode: taint` rules (sources + sinks + sanitizers). Reserve single-pattern rules for
"dangerous API present" / misconfiguration checks (e.g. any `BinaryFormatter.Deserialize`,
`TypeNameHandling != None`, `DtdProcessing.Parse` with non-null resolver, `EnableViewStateMac=false`).

---

## CWE-89 — SQL Injection (A03:2021 Injection)

**Coverage themes (recall-critical):**
- **ADO.NET core:** the danger is a `CommandText` (or constructor arg) built by **string
  concatenation or `$"..."` interpolation**, then run via any `ExecuteReader / ExecuteNonQuery /
  ExecuteScalar / ExecuteXmlReader` (+ `Async`). This is provider-agnostic — `SqlCommand`,
  `NpgsqlCommand`, `MySqlCommand`, `OracleCommand`, `SQLiteCommand`, `OleDbCommand`, `OdbcCommand`
  all derive from `DbCommand`.
- **Critical nuance (same as Java `PreparedStatement`):** adding `SqlParameter`s does **not**
  help if the `CommandText` itself was concatenated. Detect concatenation/interpolation *into the
  command text*, not merely the absence of parameters.
- **EF Core raw SQL:** `FromSqlRaw` / `ExecuteSqlRaw` / `SqlQueryRaw` are injectable when given a
  concatenated/interpolated string. The `...Interpolated` variants and `FromSql(FormattableString)`
  are **safe when the interpolation is inline** (`$"... {id}"`) because the compiler captures the
  holes as `DbParameter`s — they become *unsafe only* if the `FormattableString` was pre-assembled
  by concatenation. `{0}` + `params object[]` in `FromSqlRaw` is also safe (args parameterized).
- **EF6 / ObjectContext:** `Database.SqlQuery` / `ExecuteSqlCommand`, `ObjectContext.ExecuteStoreQuery /
  ExecuteStoreCommand`, ESQL `CreateQuery`.
- **Dapper:** every `Query* / Execute* / ExecuteScalar / ExecuteReader / QueryMultiple` overload
  takes a raw SQL string. Safety comes from a **constant SQL string + a parameter object**
  (`new { id }`) with `@named` placeholders — not from Dapper itself.
- **Other ORMs / builders:** NHibernate `CreateSQLQuery` (native) / `CreateQuery` (HQL) /
  `Restrictions.Sql`; ServiceStack OrmLite `SqlList/ExecuteSql`; linq2db, RepoDb, PetaPoco/NPoco,
  SqlKata `Raw/WhereRaw/OrderByRaw`.
- **Dynamic identifiers:** table/column/`ORDER BY`/sort-direction names **cannot** be parameterized
  — splicing tainted identifiers needs an allowlist; flag this distinctly.
- **NoSQL family (folded here, see also CWE-943):** MongoDB `$where`/`BsonDocument.Parse`, Cosmos
  `QueryDefinition` concatenation, RavenDB `RawQuery`.

**Sanitizers:** parameterized commands (`@p` placeholders + `SqlParameter`) over **constant**
command text; EF Core LINQ; `FromSqlInterpolated`/`ExecuteSqlInterpolated` with **inline**
interpolation; `FromSqlRaw` with `{0}` + args; Dapper with a param object; allowlist/`TryParse` for
identifiers and numeric tokens.

**FP traps:** parameterized command over constant text; pure LINQ; inline interpolated EF calls;
Dapper with const SQL + param object; concatenation of compile-time constants / `nameof()`.

---

## CWE-79 — Cross-Site Scripting (A03:2021 Injection)

**Key principle:** Razor (`.cshtml`) and `<%: %>` (WebForms 4.0+) **HTML-encode by default**. XSS in
.NET is almost always an explicit *bypass* of that encoding, or output in a context HTML-encoding
does not cover.

**Sinks — encoding bypasses:**
- **Razor / MVC:** `@Html.Raw(...)`, `new HtmlString(...)`, `MvcHtmlString.Create(...)`, returning
  `IHtmlContent`/`IHtmlString` built from tainted text, `TagBuilder.InnerHtml.AppendHtml(...)`,
  `HtmlContentBuilder.AppendHtml(...)`.
- **Blazor:** `(MarkupString)userInput` / `new MarkupString(...)` renders raw HTML;
  `JSRuntime.InvokeAsync("eval"/"document.write", ...)`.
- **WebForms / classic:** `Response.Write(...)`, `<%= tainted %>` (un-encoded vs `<%: %>`),
  `Literal.Text` with `Mode = PassThrough`, `HtmlGenericControl.InnerHtml`,
  `ClientScriptManager.RegisterStartupScript`.
- **Minimal API / raw responses:** `Results.Content(tainted, "text/html")`,
  `ContentResult { Content = tainted, ContentType = "text/html" }`, `HttpResponse.WriteAsync(...)`
  with a `text/html` content type, returning a string used as HTML.

**Context nuance (recall-critical):** HTML-encoding is **not** sufficient inside a `<script>`
block, an event handler, `href="javascript:"`, a `style`/CSS context, or an unquoted attribute —
those need `JavaScriptEncoder`, `UrlEncoder`, or `HtmlAttributeEncode`. A tainted value HTML-encoded
but placed in a `<script>` is still XSS.

**Sanitizers:** Razor default encoding; `<%: %>`; `HtmlEncoder.Default` / `JavaScriptEncoder.Default`
/ `UrlEncoder.Default` (context-appropriate); legacy AntiXSS `Encoder.*`; an HTML sanitizer allowlist
(`HtmlSanitizer`/`Ganss.Xss`) for rich text. `HttpUtility.HtmlEncode`/`WebUtility.HtmlEncode` cover
**HTML body only** — not attribute/JS/URL.

**FP traps:** plain `@model.Prop`; `<%: %>`; `Html.Raw` over a constant; `MarkupString` over a
trusted constant; `Html.Raw(System.Text.Json...)` where the JSON encoder already escapes `<>&`.

---

## CWE-78 — OS Command Injection (A03:2021 Injection)

**Sinks — `System.Diagnostics.Process` + shell wrappers:**
- `Process.Start(fileName)`, `Process.Start(fileName, arguments)`,
  `Process.Start(fileName, IEnumerable<string> arguments)` (.NET Core `ArgumentList` form),
  `Process.Start(ProcessStartInfo)`.
- `ProcessStartInfo.Arguments = <tainted>` (the **string** form is tokenized — argument splitting),
  `ProcessStartInfo.FileName = <tainted>` (attacker chooses the executable),
  `ProcessStartInfo.ArgumentList.Add(<tainted>)` (per-arg, but a tainted `FileName` is still RCE),
  `UseShellExecute = true` (shell interprets — broadest injection).
- **Shell wrapper pattern (classic):** `Process.Start("cmd.exe", "/c " + x)`, `bash -c "..."`,
  `sh -c`, `powershell -Command ...`, `pwsh -c`.
- **PowerShell SDK:** `PowerShell.AddScript(x).Invoke()`, `AddCommand`, `ScriptBlock.Create(x)`,
  `Runspace.CreatePipeline(x)`.
- **Legacy / wrappers:** `Microsoft.VisualBasic.Interaction.Shell(x)`, WScript.Shell interop,
  CliWrap `WithArguments(string)` (raw, **not** escaped), Medallion.Shell `Command.Run`.

**Two injection mechanics (cover both):** (1) **argument splitting** — the `string` `Arguments`
form / `cmd /c` / `bash -c` tokenizes, so untrusted text adds args or chains commands; (2) **executable
choice** — a tainted `FileName` runs an arbitrary program. `ArgumentList` (array) prevents splitting
but not (2).

**Sanitizers:** `ArgumentList` (per-arg) **with** a fixed/allowlisted `FileName` and
`UseShellExecute=false`; an enum/dictionary allowlist mapping a user key → a fixed exe; strict regex
allowlist on args; CliWrap `WithArguments(IEnumerable<string>)`.

**FP traps:** constant `FileName` + constant `Arguments`; `ArgumentList` of validated tokens only;
launching a fixed well-known exe with numeric/enum args.

---

## CWE-22 — Path Traversal / LFI (A01:2021 Broken Access Control)

**Sinks — every `System.IO` filesystem entry point fed a tainted path:** `File.ReadAll*` /
`WriteAll*` / `AppendAll*` / `Open*` / `Create*` / `Copy` / `Move` / `Delete` / `Replace` (+ `Async`);
`new FileStream/StreamReader/StreamWriter/FileInfo(...)`; `Directory.GetFiles/EnumerateFiles/...`,
`CreateDirectory/Delete/Move`, `new DirectoryInfo(...)`.

**The `Path.Combine` pitfall (recall-critical):** `Path.Combine(baseDir, userInput)` does **not**
contain the result — if `userInput` is rooted (`/etc/passwd`, `C:\...`) or contains `..`, the result
escapes `baseDir`. Likewise `Path.GetFullPath(tainted)` without a containment check.

**ASP.NET-specific:** `PhysicalFile(...)` / `File(...)` / `Results.File`/`Results.PhysicalFile`,
`IFileProvider.GetFileInfo` / `PhysicalFileProvider` with a tainted subpath, `WebRootPath +
Path.Combine(tainted)`. **Legacy:** `Server.MapPath(tainted)` → `File.*`, `Response.WriteFile` /
`TransmitFile`, `Content-Disposition; filename=` injection.

**Zip Slip:** `ZipArchiveEntry.ExtractToFile(...)` / `ZipFile.ExtractToDirectory` /
SharpCompress / DotNetZip extraction using `entry.FullName` without a per-entry containment check —
the archive entry name is untrusted and can contain `../`.

**Sanitizers:** `Path.GetFileName(userInput)` to strip directory components; canonicalize-then-contain
(`Path.GetFullPath(combined).StartsWith(Path.GetFullPath(baseDir) + Path.DirectorySeparatorChar)` —
note the trailing separator to avoid `base` vs `base-evil` prefix bypass); allowlist of filenames /
id→fixed-path mapping; reject `..`, separators, `:`, rooted paths, and `Path.GetInvalidFileNameChars`.

**FP traps:** `Path.Combine(baseDir, Path.GetFileName(input))`; constant/whitelisted path; contained
relative path validated against a canonical base.

---

## CWE-918 — Server-Side Request Forgery (A10:2021)

**Sinks — anything that issues an outbound request to a tainted URL/host:**
- **HttpClient:** `GetAsync` / `GetStringAsync` / `GetByteArrayAsync` / `GetStreamAsync` /
  `PostAsync` / `PutAsync` / `PatchAsync` / `DeleteAsync` / `SendAsync(new HttpRequestMessage(...,
  tainted))` / `GetFromJsonAsync` / `PostAsJsonAsync`.
- **Legacy:** `WebRequest.Create(tainted)` / `WebRequest.CreateHttp`, `HttpWebRequest`,
  `WebClient.DownloadString/Data/File/OpenRead/Upload*`.
- **Higher-level clients:** RestSharp `RestClient(baseUrl)` / `RestRequest(resource)`, Flurl
  `url.GetAsync()`/`new Url(tainted)`, Refit/Polly clients with a tainted `BaseAddress`.
- **Other request-issuing surfaces:** `FtpWebRequest`, `ClientWebSocket.ConnectAsync`, mail relay
  host, **XML loaders fetching a tainted URL** (XXE + SSRF — `XmlUrlResolver.GetEntity`), HTML/PDF/
  image renderers (wkhtmltopdf, ImageSharp/SkiaSharp remote load), and any "fetch this URL"/webhook/
  URL-preview feature.

**Sanitizers:** exact-match host/domain allowlist resolved **before** the request; scheme allowlist
(https only) + reject userinfo (`user@host`); resolve DNS and block private/link-local/loopback
ranges (10/8, 172.16/12, 192.168/16, 127/8, 169.254/16 incl. cloud metadata `169.254.169.254`, `::1`,
`fc00::/7`) and **re-check after redirects** (disable `AllowAutoRedirect` or re-validate each hop);
map an enum/id → a fixed internal endpoint.

**FP traps:** constant/config URL; `HttpClient` with a fixed `BaseAddress` and only a validated/
allowlisted relative path appended; tainted value used only as a query value on a constant host.

---

## CWE-502 — Insecure Deserialization (A08:2021)

**Always-dangerous formatters (flag any usage — RCE via gadget chains, ysoserial.net):**
`BinaryFormatter.Deserialize/UnsafeDeserialize` (obsolete; **removed in .NET 9**), `SoapFormatter`,
`NetDataContractSerializer` (serializes CLR type info), `LosFormatter` and `ObjectStateFormatter`
(ViewState — `EnableViewStateMac=false` is the classic RCE), MSMQ `BinaryMessageFormatter`.

**Type-name-driven serializers (dangerous when the *type* comes from the data):**
- **Newtonsoft.Json:** `TypeNameHandling = Auto|Objects|All|Arrays` (anything but `None`) without a
  strict `SerializationBinder` allowlist. This is the single most common .NET deserialization bug.
- `JavaScriptSerializer` with a `SimpleTypeResolver`/custom `JavaScriptTypeResolver` (honors `__type`).
- `DataContractJsonSerializer` / `DataContractSerializer` with attacker-controlled known-types or a
  permissive `DataContractResolver`.
- `new XmlSerializer(Type.GetType(tainted))` — tainted target type.
- `fastJSON` / `Jil` / ServiceStack.Text with `$type`/`__type` hints enabled.
- **YAML:** YamlDotNet/SharpYaml deserializing untrusted YAML to `object`/`dynamic` or with
  tag-based arbitrary type resolution.
- **Known gadget triggers (presence is a red flag):** `ObjectDataProvider`, `XamlReader.Load/Parse`,
  `DataSet.ReadXml`, `ResXResourceReader`, `Activator.CreateInstance(Type.GetType(tainted))`.

**Sanitizers:** **System.Text.Json** (no type-name handling by default — target type fixed by C#);
Newtonsoft `TypeNameHandling.None` (default); if polymorphism is needed, a strict `ISerializationBinder`
allowlist; `XmlSerializer`/`DataContractSerializer` over a **fixed compile-time Type**; restricted
known-types/resolver allowlist; signed/HMAC ViewState (`EnableViewStateMac`, `MachineKey`).

**FP traps:** `System.Text.Json.JsonSerializer.Deserialize<T>` with a concrete `T`; Newtonsoft
`DeserializeObject<T>` with default settings; `XmlSerializer`/`DataContractSerializer` over a fixed
type with no resolver. (Still flag `BinaryFormatter` even on "trusted" data — it is deprecated.)

---

## CWE-501 — Trust Boundary Violation (A04:2021 Insecure Design)

**KNOWN RECALL GAP — zero existing rules.** The core pattern: untrusted **request** data written
**directly into a session** (or another trusted store) **without validation**, so later reads treat
attacker-controlled data as trusted. Detect taint flowing from a request **source** into a
session-write **sink** with no validating sanitizer in between.

**Sinks — session writes:**
- **ASP.NET Core:** `HttpContext.Session.SetString(key, tainted)`, `SetInt32(...)`, `Set(key, byte[])`
  (the `ISession` extension methods).
- **Legacy System.Web:** `Session["key"] = tainted`, `HttpContext.Current.Session["key"] = tainted`,
  `Session.Add("key", tainted)`, `Page.Session[...] = tainted`.

**Sinks — other trusted stores the same rule should cover:** `HttpContext.Items["key"] = tainted`
(per-request bag read elsewhere as trusted), `Application["key"] = tainted` (app-wide state),
`IMemoryCache.Set`/`Cache.Insert` of raw request data later trusted, `TempData["key"] = tainted`,
`ClaimsIdentity.AddClaim(new Claim(type, tainted))` (promoting raw request data into identity), and
writing raw request values into an auth cookie/ticket.

**Sources:** `Request.QueryString`/`Form`/`Params`/`Cookies`/`Headers`/`ServerVariables` (System.Web);
`HttpContext.Request.Query`/`Form`/`Headers`/`Cookies`/`RouteValues` (Core);
`[FromQuery]`/`[FromRoute]`/`[FromBody]`/`[FromForm]`/`[FromHeader]` and `[BindProperty]` model-bound
values; WebForms control inputs; deserialized body fields.

**Sanitizers (what makes the store-write safe):** type/range/format validation **before** the write
(`int.TryParse`, `Guid.TryParse`, enum parse, regex allowlist); allowlist membership check; storing a
**server-derived** value instead of the raw request value (e.g. the authenticated user's id from
`User.FindFirst(...)`, or an entity id looked up from the DB); a `ModelState.IsValid` gate with
DataAnnotations (`[Required]`/`[Range]`/`[RegularExpression]`) on the bound property;
canonicalize-then-store-the-normalized-result.

**FP traps:** storing a server-generated/authenticated value (principal claim, CSRF token, fresh GUID)
into session; value validated/parsed immediately before the write; writing a constant/literal; writing
to a request-scoped variable that is never later trusted (no boundary crossed).

---

## CWE-611 — XML External Entity (XXE) (A05:2021 Security Misconfiguration)

**.NET-specific nuance:** modern frameworks (.NET Framework 4.5.2+, .NET Core/5+) make `XmlReader`
**safe by default** (DTD processing disabled). XXE arises when code *re-enables* it. Flag the
*configuration* + a tainted load.

**Sinks:** `XmlDocument.Load/LoadXml(tainted)` when `XmlResolver` is **not** set to `null` (the
default resolver resolves external entities/DTDs); `new XmlTextReader(tainted)` (unsafe defaults on
old frameworks); `XmlReader.Create(tainted, settings)` where `settings.DtdProcessing = Parse` **and**
`XmlResolver != null`; `XDocument`/`XPathDocument` over such a reader; `XslCompiledTransform.Load` with
`EnableScript`/`EnableDocumentFunction` (also RCE); `DataSet.ReadXml` (XXE + deserialization gadget);
`XmlSerializer.Deserialize` over an unsafe reader.

**Sanitizers:** `XmlReaderSettings { DtdProcessing = Prohibit (or Ignore), XmlResolver = null }`;
`XmlDocument.XmlResolver = null` before load; `XmlSecureResolver` if DTDs are required.

**FP traps:** `XmlReader.Create` with default settings on modern frameworks; `XmlDocument` with
`XmlResolver = null`; constant/trusted XML.

---

## CWE-643 — XPath Injection (A03:2021 Injection)

**Sinks:** `XmlNode/XmlDocument.SelectNodes/SelectSingleNode(concatenated xpath)`,
`XPathNavigator.Select/SelectSingleNode/Evaluate(tainted)`, `XPathExpression.Compile(concatenated)`,
`XPathSelectElements/XPathSelectElement(tainted)` (LINQ-to-XML). Common in XML-backed auth where a
username/password is concatenated into the locator expression.

**Sanitizers:** parameterized XPath via `XsltContext`/`IXsltContextVariable` variables; escape quotes
and XPath metacharacters; regex allowlist validation.
**FP traps:** constant XPath; expression built only from validated enum/allowlisted node names.

---

## CWE-90 — LDAP Injection (A03:2021 Injection)

**Sinks:** `new DirectorySearcher(concatenatedFilter)` / `DirectorySearcher.Filter =` concatenation
(`System.DirectoryServices`); `new DirectoryEntry("LDAP://..." + tainted)` (path/DN injection);
`SearchRequest(dn, concatenatedFilter, scope, ...)` + `LdapConnection.SendRequest(...)`
(`System.DirectoryServices.Protocols`); Novell.Directory.Ldap `Search`; `PrincipalSearcher` built from
raw input. There is **no parameterized LDAP API** — escaping/allowlisting is the only fix.

**Sanitizers:** escape filter metacharacters per RFC 4515 (`\28 \29 \5c \2a \00`) — e.g. AntiXSS
`Encoder.LdapFilterEncode`/`LdapDistinguishedNameEncode`; strict alphanumeric allowlist.
**FP traps:** constant filter; search term `LdapFilterEncode`'d before concatenation; allowlisted value.

---

## CWE-601 — Open Redirect (A01:2021 Broken Access Control)

**Sinks:** `Response.Redirect(tainted)` / `RedirectPreserveMethod`, `Controller.Redirect(tainted)` /
`RedirectResult` / `RedirectPermanent`, `Results.Redirect(tainted)` (Minimal API),
`RedirectToAction/RedirectToRoute` with tainted components, `return Redirect(returnUrl)` without a
local check, setting the `Location` header directly, and echoing an OAuth `redirect_uri` without an
allowlist. Typical source: a `returnUrl`/`next`/`url` query param or the `Referer` header.

**Sanitizers:** `Url.IsLocalUrl(returnUrl)` guard; `LocalRedirect(returnUrl)` (throws on non-local);
destination-host allowlist; only redirect to a relative path that starts with `/` but **not** `//` or
`/\` (protocol-relative bypass) and has no scheme/host.
**FP traps:** `LocalRedirect`/guarded `Redirect`; redirect to a constant route.

---

## CWE-94 — Code Injection / SSTI / Dynamic Compilation (A03:2021 Injection)

**Sinks:** Roslyn `CSharpScript.EvaluateAsync/RunAsync(tainted)`; `CodeDomProvider.CompileAssemblyFromSource`;
`Reflection.Emit`/`DynamicMethod` from tainted input; **template engines** rendering a tainted template
string (RazorEngine/RazorLight `CompileRenderAsync`, Scriban, DotLiquid, Fluid, Handlebars.Net, Mustache)
→ SSTI/RCE; `DataBinder.Eval`; **Dynamic LINQ** (`System.Linq.Dynamic.Core` `Where/Select(tainted
expression)`); expression evaluators (NCalc, Flee, DynamicExpresso); `Activator.CreateInstance(Type.GetType(tainted))`
/ `Assembly.Load`; `XamlReader.Parse/Load`; embedded JS engines (Jint/ClearScript) `Evaluate/Execute`.

**Sanitizers:** never evaluate user input as code — use a fixed template, pass data as model only;
sandbox the template engine (disable member access, restrict types/functions); allowlist type/expression
tokens.
**FP traps:** constant template/expression from a trusted location; data passed as model values into a
fixed template (not the template text itself).

---

## CWE-943 — NoSQL Injection (A03:2021 Injection)

**Sinks:** MongoDB `BsonDocument.Parse(concatenated JSON)` used as a filter, `new BsonDocument("$where",
userJs)` / `$where` with user JavaScript, `FilterDefinition<T>` from a raw JSON string; Cosmos
`GetItemQueryIterator(new QueryDefinition(concatenated SQL))` without `.WithParameter`; RavenDB
`RawQuery`. A subtle variant: binding a request JSON value to `object`/`dynamic` lets an attacker submit
a query **operator** (`{"$ne":null}`) where a scalar was expected.

**Sanitizers:** typed `Builders<T>.Filter.Eq(...)` with strongly-typed values; deserialize to a concrete
typed model (not `object`/`dynamic`/`BsonDocument`); Cosmos `.WithParameter(...)`; validate that user
input is a scalar, not an operator object.
**FP traps:** typed `Builders<T>.Filter` with literal field names; strongly-typed query params.

---

## CWE-113 — HTTP Response Splitting / Header Injection (A03:2021 Injection)

**Sinks:** `Response.Headers["X-..."] = tainted`, `Response.AddHeader/AppendHeader(name, tainted)`
(System.Web), `Response.Cookies.Append(name, taintedValue)` / manual `Set-Cookie`,
`Response.Redirect(tainted with CRLF)` (Location injection), `Content-Disposition; filename=` from
tainted input. Modern ASP.NET Core **throws** on CR/LF in header values; legacy `System.Web` may not.

**Sanitizers:** reject/strip `\r`/`\n` from header values; use framework cookie APIs (which encode)
rather than building headers manually; allowlist validation.
**FP traps:** constant header values; stacks that already reject CRLF; URL-encoded value.

---

## Sources — Authoritative References

- OWASP Cheat Sheets: [SQL Injection Prevention], [Cross-Site Scripting Prevention],
  [OS Command Injection Defense], [Deserialization], [SSRF Prevention], [XML External Entity Prevention],
  [Unvalidated Redirects and Forwards], [LDAP Injection Prevention], [DotNet Security].
  https://cheatsheetseries.owasp.org/
- OWASP Top 10 (2021): A01 Broken Access Control, A03 Injection, A04 Insecure Design,
  A05 Security Misconfiguration, A08 Software & Data Integrity Failures, A10 SSRF.
- MITRE CWE: [CWE-89], [CWE-79], [CWE-78], [CWE-22], [CWE-918], [CWE-502],
  [CWE-501 Trust Boundary Violation](https://cwe.mitre.org/data/definitions/501.html),
  [CWE-611], [CWE-643], [CWE-90], [CWE-601], [CWE-94], [CWE-943], [CWE-113].
- Microsoft Learn:
  [BinaryFormatter security guide](https://learn.microsoft.com/dotnet/standard/serialization/binaryformatter-security-guide),
  [EF Core SQL Queries / FromSqlRaw vs FromSqlInterpolated](https://learn.microsoft.com/ef/core/querying/sql-queries),
  [ProcessStartInfo.UseShellExecute](https://learn.microsoft.com/dotnet/api/system.diagnostics.processstartinfo.useshellexecute),
  [CA3075 Insecure DTD Processing](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca3075),
  [CA3005 LDAP Injection](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca3005),
  [Preventing Open Redirection Attacks (C#)](https://learn.microsoft.com/aspnet/mvc/overview/security/preventing-open-redirection-attacks),
  [Model Binding](https://learn.microsoft.com/aspnet/core/mvc/models/model-binding).
- CodeQL C# query help (LDAP/SQL/SSRF/path injection): https://codeql.github.com/codeql-query-help/csharp/
- SecureFlag Knowledge Base (.NET): SQL Injection, OS Command Injection, Unsafe Deserialization,
  Open Redirect, XXE. https://knowledge-base.secureflag.com/
- ysoserial.net (gadget chains) & PayloadsAllTheThings .NET Deserialization.
- DevExpress/Blazor XSS guidance (MarkupString); Kévin Chalet "Why you should never use Html.Raw".
