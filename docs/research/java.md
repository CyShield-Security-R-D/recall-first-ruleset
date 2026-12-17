# Java SAST Detection Knowledge Base (DKB)

**Scope:** Java source taint-analysis rules for the vygl-rules project.
**Priority:** RECALL. The sink inventory must be exhaustive enough that detection
rules miss no variant/overload/alias/wrapper. Precision is recovered with the
`sanitizers` and `fp_traps` lists, not by shrinking sink coverage.

This document is the human-readable companion to `java.yaml` (machine-readable,
consumed by rule work). Where the two disagree, `java.yaml` is authoritative for
the literal sink/source strings.

## How to read this

For each vulnerability class:
- **Sinks** — the dangerous call that, given tainted input, realises the bug. Listed
  exhaustively (every overload, every common library). `Type.method(...)` means *any
  overload* on that type or any assignable subtype.
- **Sources** — where untrusted data enters. The Java web source set is largely shared
  across classes (Servlet `request.*`, Spring `@RequestParam`/`@PathVariable`/`@RequestBody`,
  JAX-RS `@QueryParam`/`@PathParam`, etc.), so it is repeated deliberately per class for
  self-contained rule authoring.
- **Sanitizers** — calls/patterns that neutralise taint and should cut a finding.
- **FP traps** — patterns that *look* like the sink but are safe; encode these as
  `pattern-not` / `pattern-not-inside` / `pattern-sanitizers` to hold precision.

Prefer `mode: taint` rules (sources + sinks + sanitizers) per the project rule schema;
reserve single-pattern rules for "dangerous API present" / misconfiguration checks
(e.g. `enableDefaultTyping`, unhardened XML factories, `XMLDecoder`).

---

## CWE-89 — SQL Injection (A03:2021 Injection)

**Coverage themes (recall-critical):**
- **JDBC core:** every `Statement.execute*` overload — `execute`, `executeQuery`,
  `executeUpdate`, `executeLargeUpdate`, `addBatch`. Plus `Connection.prepareStatement /
  prepareCall / nativeSQL` *when the SQL text itself is concatenated*.
- **Critical nuance:** a `PreparedStatement` is only safe when the **SQL string is
  constant**. If the query text was built by concatenating user input, the surviving
  `?` bindings do nothing — it is still injectable. Detect concatenation into the
  `prepareStatement(...)` argument, not merely the presence of `PreparedStatement`.
- **Spring JDBC:** `JdbcTemplate.query / queryForObject / queryForList / queryForMap /
  queryForRowSet / queryForStream / execute / update / batchUpdate` and the
  `NamedParameterJdbcTemplate` equivalents — all take the SQL string first.
- **JPA:** `createQuery` (JPQL), `createNativeQuery` (3 overloads), `createNamedQuery`,
  `createStoredProcedureQuery`.
- **Hibernate:** `Session.createQuery` (HQL), `createSQLQuery`/`createNativeQuery`,
  `StatelessSession.*`, and the easily-missed escapes: `createFilter`,
  `Restrictions.sqlRestriction`, `Projections.sqlProjection / sqlGroupProjection`,
  `Session.doWork` reaching a raw `Statement`, dynamic `@Where`/`@Filter`.
- **MyBatis:** `${...}` string substitution (unsafe) vs `#{...}` parameter binding
  (safe) — in mapper XML and `@Select`/`@Update`/`@Insert`/`@Delete` annotations.
- **jOOQ / QueryDSL / Spring Data:** `DSLContext.fetch/execute(String)`, `DSL.sql/field/
  table(String)`, `Expressions.template`, `@Query(nativeQuery=true)` with concatenation.
- **NoSQL (folded into the injection family):** Mongo `BasicQuery(<concatenated JSON>)`,
  `$where` with user JS.

**Sanitizers:** parameterized queries (`?` / `:named` / `?1`) with **constant SQL text**,
ORM Criteria/type-safe DSL, MyBatis `#{}`, strict allowlist for un-parameterizable
identifiers (table/column/`ORDER BY`/`ASC|DESC`), numeric casting of a single token.

**FP traps:** `PreparedStatement` with `?` over a **constant** literal; constant/literal
SQL; concatenation of compile-time constants only; MyBatis `#{}` misread as `${}`.

---

## CWE-78 — OS Command Injection (A03:2021 Injection)

**Sinks — every `Runtime.exec` overload + `ProcessBuilder` surface:**
- `Runtime.exec(String)`, `exec(String[])`, `exec(String, String[])`,
  `exec(String[], String[])`, `exec(String, String[], File)`, `exec(String[], String[], File)`.
- `new ProcessBuilder(String...)` / `(List<String>)`, `ProcessBuilder.command(...)`,
  `.start()`, `.startPipeline(...)` (Java 9+).
- Library wrappers: Apache Commons Exec (`CommandLine.parse(String)` — note this one
  *does* shell-tokenize — and `DefaultExecutor.execute`), zt-exec
  (`ProcessExecutor.command/commandSplit/execute`), Groovy `String.execute()`.

**Two distinct injection mechanics (both must be covered):**
1. **Argument splitting** — single-`String` `Runtime.exec` overloads tokenize on
   whitespace, so untrusted text adds arguments. The arg-array form prevents this.
2. **Shell interpretation** — when the invoked program *is* a shell/interpreter
   (`sh -c`, `bash -c`, `cmd.exe /c`, `powershell -Command`), the remainder is
   interpreted and **even the array form is injectable**. Flag `sh`/`-c`/tainted-arg
   patterns specifically.

**Sanitizers:** arg-array with a fixed command + each arg a separate element and **no
shell**; command allowlist; per-arg allowlist regex; replace user filenames with
UUIDs/hashes (OWASP OS Command Injection Defense Cheat Sheet); prefer native libraries.

**FP traps:** fully-constant command + args; arg validated against an allowlist.
*Not* a safe trap: arg-array whose program is a shell with a tainted `-c` payload.

---

## CWE-79 — Cross-Site Scripting (A03:2021)

**Servlet write sinks (text and binary):**
- `response.getWriter().print / println / printf / format / write / append` (all overloads,
  including `write(char[])`, `write(int)`, `append(CharSequence)`), and any
  `PrintWriter` wrapping the response stream.
- `response.getOutputStream().write(byte[])` / `ServletOutputStream.print / println` —
  the **byte-stream sink** (UTF-8 HTML) is frequently missed.
- `response.sendError(int, String)` when the message is reflected.

**JSP / EL / template sinks (unescaped variants are the high-signal ones):**
- JSP scriptlet `<%= request.getParameter(...) %>`; EL `${param.x}`/`${header.x}` rendered raw.
- `<c:out value>` **only** when `escapeXml='false'`.
- Thymeleaf `th:utext` and unescaped inlining `[(...)]`; FreeMarker `${}` with auto-escape
  off / `<#noescape>`; Velocity unescaped `$var`; Mustache/Handlebars `{{{ }}}`;
  Pebble `| raw`; Grails GSP `<%= %>`.
- JSF `h:outputText escape='false'`.

**Spring MVC:** `@ResponseBody`/`@RestController`/`ResponseEntity<String>` returning HTML
content type with reflected input; model attributes rendered by a non-escaping template;
**view name from input** (also SSTI / CWE-1336).

**Sanitizers (context-correct):** OWASP Java Encoder (`Encode.forHtml / forHtmlAttribute /
forJavaScript / forUriComponent / forCssString`), ESAPI `encodeForHTML/...`, Spring
`HtmlUtils.htmlEscape`, Apache Commons Text `StringEscapeUtils.escapeHtml4`, JSP `<c:out>`
default escaping, template auto-escaping ON, OWASP Java HTML Sanitizer for rich text,
non-HTML content type + `X-Content-Type-Options: nosniff`.

**FP traps:** output as `application/json`/`text/plain` with nosniff; value passed through
an encoder first; constant strings; `th:text` (auto-escaped) misread as `th:utext`;
numeric/boolean values. **Context warning:** HTML-escaping is *not* sufficient for
JS/URL/CSS contexts — flag input reaching those even if HTML-escaped.

---

## CWE-22 — Path Traversal / Arbitrary File Access (A01:2021)

**Sinks span java.io, NIO, Servlet resource resolution, Spring, libraries, and archives:**
- **java.io:** `new File(...)` (all 4 ctors), `FileInputStream/FileOutputStream`,
  `FileReader/FileWriter`, `RandomAccessFile`, `PrintStream(String)`, `PrintWriter(String)`.
- **java.nio.file (as important as java.io):** `Paths.get`, `Path.of`, `FileSystem.getPath`,
  `Files.newInputStream/newOutputStream/newBufferedReader/newBufferedWriter`,
  `Files.readAllBytes/readAllLines/readString/lines/write/writeString`,
  `Files.copy/move/delete/deleteIfExists/createFile/createDirectories`, `Files.newByteChannel`,
  `FileChannel.open`.
- **Servlet / web resource:** `ServletContext.getResourceAsStream/getResource/getRealPath`,
  `request.getRequestDispatcher(<tainted>).forward/include` (classic file-disclosure),
  `Class(Loader).getResourceAsStream`.
- **Spring:** `ResourceLoader/ApplicationContext.getResource`, `FileSystemResource`,
  `UrlResource`, `ClassPathResource`, MVC `forward:`/`file:` + input, `ResourceUtils.getFile`.
- **Libraries:** Commons IO `FileUtils.*`, Guava `Files.*`, Apache VFS `resolveFile`.
- **Zip Slip (CWE-22 variant, often missed):** writing `ZipEntry.getName()` /
  `TarArchiveEntry.getName()` under a dest dir without canonicalization.
- **Upload write-side:** `MultipartFile.transferTo(...)`, `Part.write(filename)` with a
  tainted original filename.

**Sanitizers:** canonicalize **then** prefix-check
(`getCanonicalPath().startsWith(base + separator)` or NIO `normalize()` + `startsWith`);
reject `..`/null-byte/absolute markers; allowlist filenames or map opaque IDs to paths;
reduce to basename (`FilenameUtils.getName` / `Path.getFileName`). A plain `..` string
check alone is **not** sufficient (encoding/symlink bypass).

**FP traps:** path from constants/classpath literals; canonicalized + prefix-checked
input; basename-only resolution; validated-numeric-ID lookup.

---

## CWE-90 — LDAP Injection (A03:2021)

**Sinks — both the search FILTER and the base DN are injectable:**
- JNDI `DirContext.search(...)` (all overloads, incl. `Name`/`String` base and
  `Attributes` forms), `InitialDirContext`/`InitialLdapContext`/`LdapContext.search`,
  `lookup/bind/rebind/modifyAttributes` with a tainted DN.
- Spring LDAP `LdapTemplate.search/lookup/findOne/find`, `LdapQueryBuilder.filter(String)`
  with raw concatenation.
- UnboundID `Filter.create(String)` / `LDAPConnection.search`, Netscape/Novell
  `LDAPConnection.search`, Apache Directory `SearchRequest`.

**Sanitizers:** parameterized overload `search(name, filterExpr, Object[] filterArgs, ...)`
with `{0},{1}` placeholders; Spring `LdapQueryBuilder` bound params /
`LdapEncoder.filterEncode/nameEncode`; RFC 4515 (filter) and RFC 4514 (DN) escaping;
ESAPI `encodeForLDAP/encodeForDN`; input allowlist.

**FP traps:** the `filterArgs` `{0}` overload; constant filters; encoded input.
RFC 4515 specials: `( ) * \ NUL`.

---

## CWE-643 — XPath Injection (A03:2021)

**Sinks:** `javax.xml.xpath.XPath.compile(String)` / `evaluate(String, ...)` (all
overloads), `XPathExpression.evaluate` compiled from tainted text, plus library APIs:
Apache `XPathAPI/CachedXPathAPI`, Jaxen, dom4j `Node.selectNodes/selectSingleNode` &
`DocumentHelper.createXPath`, JDOM/JDOM2 `XPathFactory.compile` / `XPath.newInstance`,
Saxon `XPathEvaluator.createExpression`.

**Sanitizers:** parameterized XPath via `XPathVariableResolver` + `$variable` (precompiled,
bound values); external-variable binding; allowlist + escaping of XPath specials;
ESAPI `encodeForXPath`; schema/type validation.

**FP traps:** `XPathVariableResolver` + `$var` parameterized form; constant expressions;
ESAPI-encoded input.

---

## CWE-502 — Deserialization of Untrusted Data (A08:2021)

**Sinks (most-to-least common in practice):**
- **Native:** `ObjectInputStream.readObject()` / `readUnshared()` / `readObjectOverride()`
  and subclasses over tainted streams.
- **XMLDecoder:** `java.beans.XMLDecoder.readObject()` — **always unsafe** (supports
  arbitrary method invocation); no safe mode exists.
- **XStream:** `XStream.fromXML(...)` (all overloads) / `unmarshal(...)`.
- **SnakeYAML:** `Yaml.load/loadAll/loadAs(...)` without `SafeConstructor` (pre-2.0 default
  is unsafe; v2.0+ safe by default).
- **Jackson polymorphic typing:** `enableDefaultTyping`/`activateDefaultTyping` (any
  overload) then `readValue`; `@JsonTypeInfo(use = Id.CLASS | Id.MINIMAL_CLASS)` + `readValue`;
  `XmlMapper` with default typing.
- **Fastjson:** `JSON.parse/parseObject` with autoType enabled.
- **Other RCE-capable libs** (Java Deserialization Cheat Sheet): json-io, Kryo (pre-5 /
  `registrationRequired=false`), Hessian/Burlap, Castor, flexjson, Genson, Jodd, jYAML,
  YamlBeans.
- **Spring/Apache wrappers:** `DeserializingConverter`, `DefaultDeserializer`,
  `JdkSerializationRedisSerializer.deserialize`, `SerializationUtils.deserialize`.
- **Ferries:** JMS `ObjectMessage.getObject()`, RMI/JNDI/LDAP responses (Log4Shell-class).

**Sanitizers:** avoid native serialization for untrusted data; `ObjectInputFilter`
allowlist (JEP 290, Java 9+ / 8u121+); Commons IO `ValidatingObjectInputStream`;
SnakeYAML `SafeConstructor` / v2.0+; Jackson strict `PolymorphicTypeValidator`; XStream
allowlist permissions; Kryo 5+ with registration required; never use `XMLDecoder` on
untrusted input; HMAC/sign trusted payloads.

**FP traps:** integrity-protected app-produced data; `ObjectInputStream` guarded by an
`ObjectInputFilter`; SnakeYAML with `SafeConstructor`/>=2.0; **plain Jackson POJO mapping
with no default typing and no class-id `@JsonTypeInfo` is SAFE — do not flag it.**

---

## CWE-611 — XML External Entity (XXE) Injection (A05:2021)

**Default JAXP configurations are UNSAFE** — flag `parse`/`unmarshal`/`transform` on
untrusted XML unless hardening is present.

**Sinks:**
- **DOM:** `DocumentBuilderFactory` → `DocumentBuilder.parse(...)`.
- **SAX:** `SAXParserFactory` → `SAXParser.parse(...)`; `XMLReader.parse(...)`.
- **StAX:** `XMLInputFactory` → `createXMLStreamReader/createXMLEventReader(...)`.
- **Transformer:** `TransformerFactory` → `Transformer.transform(StreamSource, ...)`
  (attacker XSLT = RCE via extension functions), `SAXTransformerFactory`.
- **Schema:** `SchemaFactory.newSchema` / `Validator.validate`.
- **JAXB:** `Unmarshaller.unmarshal(...)` — has **no built-in XXE switch**; the only fix
  is pre-parsing with a secured `Source`/`XMLReader`, so flag direct unmarshal of
  untrusted streams.
- **Libraries:** JDOM/JDOM2 `SAXBuilder.build`, dom4j `SAXReader.read`/`DocumentHelper.parseText`,
  XOM `Builder.build`, Apache `Digester.parse`, Spring OXM `Jaxb2Marshaller`, SAAJ/SOAP.
- XML-bearing uploads: SVG/DOCX/XLSX/SAML/SOAP/RSS.

**Sanitizers (per OWASP XXE Prevention Cheat Sheet):**
`disallow-doctype-decl=true`; disable `external-general-entities` /
`external-parameter-entities`; `FEATURE_SECURE_PROCESSING=true`; `setXIncludeAware(false)`;
`setExpandEntityReferences(false)`; StAX `SUPPORT_DTD=false`,
`IS_SUPPORTING_EXTERNAL_ENTITIES=false`; Transformer/Schema `ACCESS_EXTERNAL_DTD=''`,
`ACCESS_EXTERNAL_STYLESHEET/SCHEMA=''`; JAXB pre-parse with hardened `XMLReader`.

**FP traps:** factory with `disallow-doctype-decl=true`; secure-processing + external
entities disabled; StAX `SUPPORT_DTD=false`; only trusted XML parsed. (Most JAXP defaults
are unsafe — do not assume safety from absence of explicit unsafe config.)

---

## CWE-918 — Server-Side Request Forgery (A10:2021)

**Sinks — cover ALL client stacks; the URL/URI argument is the taint target:**
- **java.net:** `new URL(String).openConnection()/openStream()/getContent()`,
  `URI.create(...).toURL().openConnection()`, `HttpURLConnection.connect/getInputStream`,
  `Socket(host, port)`.
- **JDK 11 HttpClient:** `HttpClient.send/sendAsync`, `HttpRequest.newBuilder().uri(<tainted>)`.
- **Spring RestTemplate (every verb takes the URL):** `getForObject/getForEntity/
  postForObject/postForEntity/postForLocation/put/delete/patchForObject/exchange/execute/
  headForHeaders/optionsForAllow`.
- **Spring WebClient / RestClient:** `.uri(<tainted>).retrieve()/exchange()`,
  `WebClient.create(<tainted base>)`.
- **Apache HttpClient 4.x & 5.x:** `execute(HttpUriRequest)` with `new HttpGet/HttpPost(<tainted>)`.
- **OkHttp:** `OkHttpClient.newCall(Request.url(<tainted>)).execute/enqueue`, `HttpUrl.parse`.
- **Others:** JAX-RS `Client.target(<tainted>)`, Retrofit dynamic `@Url`, Feign, Unirest,
  Jodd Http, AsyncHttpClient, `ImageIO.read(URL)`, XML SYSTEM-URL fetch (XXE-driven SSRF).

**Sanitizers:** host/domain/scheme allowlist checked **after** proper URI parsing on the
resolved host; resolve DNS and block private/link-local/loopback/metadata ranges
(127/8, 10/8, 172.16/12, 192.168/16, 169.254/16 incl. `169.254.169.254`, `::1`, `fc00::/7`);
disable or re-validate redirects; restrict scheme to http/https (block `file:`, `gopher:`,
`ftp:`, `jar:`, `netdoc:`); egress proxy/firewall.

**FP traps:** constant URL/host; host validated against an allowlist after parsing; only
the path (not host/scheme) user-controlled with a fixed safe base; hardcoded internal
service URL. **Naive defenses are bypassable** (string-prefix host check before parsing,
`localhost`-only blocklist) — DNS rebinding, decimal/hex/`[::]` IP forms, and redirects
defeat them; require parse-then-validate-resolved-host + private-range block.

---

## CWE-501 — Trust Boundary Violation (A04:2021) — KNOWN RECALL GAP

> This class currently has **zero rules** in vygl-rules and is the primary recall gap
> this DKB exists to close.

**The vulnerability:** unvalidated request data is written into a *more trusted* store
(the `HttpSession`, the `ServletContext`/application scope, a session-scoped Spring bean).
Mixing untrusted and trusted data in the same structure leads developers to later trust
unvalidated input. The canonical pattern (CodeQL / FindSecBugs `TRUST_BOUNDARY_VIOLATION`):

```java
String username = request.getParameter("username");
// BAD: written to the session without validation
request.getSession().setAttribute("username", username);
```

```java
// GOOD: validate against an allowlist before crossing the boundary
if (validator.isValidInput("HTTP parameter", username, "username", 20, false)) {
    request.getSession().setAttribute("username", username);
}
```

**Sinks:**
- `HttpSession.setAttribute(String, Object)` (javax **and** jakarta), `putValue(...)`
  (deprecated alias), `request.getSession([true]).setAttribute(...)`.
- `ServletContext.setAttribute(...)` (application scope), `ServletRequest.setAttribute(...)`
  trusted across a forward/include, JSP `PageContext.setAttribute(name, value, SESSION/
  APPLICATION_SCOPE)`.
- Spring `RequestAttributes.setAttribute(name, value, SCOPE_SESSION)`, `@SessionAttributes`/
  `SessionStatus` promotion, Spring Session repository puts.
- `PortletSession.setAttribute(...)`.

**Sources:** the standard Java web source set — `request.getParameter/getHeader/getCookies/
getQueryString/getInputStream`, `@RequestParam`/`@PathVariable`/`@RequestBody`/`@RequestHeader`/
`@CookieValue`, JAX-RS `@QueryParam`/`@PathParam`/`@HeaderParam`/`@FormParam`.

**Sanitizers:** validate against a strict allowlist/format before storing (ESAPI
`Validator.isValidInput`, Bean Validation, custom); type-convert/canonicalize into a typed
value; authenticate/authorize before persisting identity attributes; store a
server-derived/looked-up value instead of raw input; keep untrusted data in request scope.

**FP traps:** validated value before `setAttribute`; constant or server-derived/looked-up
object; primitive parsed via `Integer.parseInt` / `enum valueOf`; framework-managed
`Principal`/auth object; an object the application constructed rather than raw user text.

**Rule guidance:** write a `mode: taint` rule with the web source set as `pattern-sources`,
the `setAttribute`/`putValue` family as `pattern-sinks`, and the validators/type-conversions
above as `pattern-sanitizers`. Suggested id: `vygl.java.servlet-jsp.trust-boundary-session-setattribute`.

---

## Sources & authorities

- OWASP Top 10 (2021): A01, A03, A04, A05, A08, A10.
- OWASP Cheat Sheet Series: SQL Injection Prevention, OS Command Injection Defense,
  XSS Prevention, Path Traversal, LDAP Injection Prevention, XML External Entity (XXE)
  Prevention, Deserialization, SSRF Prevention.
- MITRE CWE: CWE-89, CWE-78, CWE-79, CWE-22, CWE-90, CWE-643, CWE-502, CWE-611, CWE-918,
  CWE-501 (Trust Boundary Violation).
- CodeQL Java query help: trust-boundary-violation, unsafe-deserialization, java-xxe,
  request-forgery / SSRF, path injection, sql injection.
- Find Security Bugs (FindSecBugs) detectors: `TRUST_BOUNDARY_VIOLATION`,
  `OBJECT_DESERIALIZATION`, `XXE_*`, `COMMAND_INJECTION`, `SQL_INJECTION_*`,
  `LDAP_INJECTION`, `XPATH_INJECTION`, `XSS_*`, `PATH_TRAVERSAL_*`, `URLCONNECTION_SSRF_FD`.
- GrrrDog Java Deserialization Cheat Sheet (RCE-capable lib/sink matrix).
- Oracle Java SE API docs: `java.lang.Runtime`, `java.lang.ProcessBuilder`,
  `java.sql.Statement`, `javax.naming.directory.DirContext`, `javax.xml.*`,
  `java.beans.XMLDecoder`, `java.io.ObjectInputStream`, `javax.servlet.http.HttpSession`.
- Spring Framework reference: JdbcTemplate, RestTemplate/WebClient/RestClient, Spring LDAP.
- SEI CERT Oracle Coding Standard for Java: IDS00-J (SQLi), IDS07-J (Runtime.exec),
  IDS16-J (XXE), SER12-J (deserialization).
