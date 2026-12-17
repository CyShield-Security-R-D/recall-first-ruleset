# CVE miss worklist

252 of 319 scored CVEs not properly caught (54 of them shape-matches: the rule fired at the vulnerable commit but also after the fix).

`same_cwe_in_file` lists vygl rules of the RIGHT CWE family that fired somewhere in the vulnerable file. Non-empty means the class is covered and the pattern missed the construct; empty means no rule of that class reached the file at all — two different kinds of work.


## javascript · redos — 18 missed

- **CVE-2024-21538** (CWE-1333, no detection) — `lib/util/escape.js:[21, 26]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2021-3765** (CWE-1333, no detection) — `src/lib/rtrim.js:[6]`
  - vygl fired 1 finding(s) from 1 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2021-3777** (CWE-1333, no detection) — `lib/tmpl.js:[1]`
  - vygl fired 4 finding(s) from 3 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2021-3803** (CWE-1333, no detection) — `src/parse.ts:[4]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2021-35065** (CWE-1333, no detection) — `index.js:[9]`
  - vygl fired 1 finding(s) from 1 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2022-21680** (CWE-1333, SHAPE-MATCH) — `src/rules.js:[28, 37, 165, 166]`
  - vygl fired 16 finding(s) from 2 rule(s) in this file; right-CWE rules present: vulnerable-regex
- **CVE-2022-25887** (CWE-1333, no detection) — `index.js:[615]`
  - vygl fired 47 finding(s) from 8 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2022-25927** (CWE-1333, no detection) — `src/ua-parser.js:[96]`
  - vygl fired 1 finding(s) from 1 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2022-21670** (CWE-1333, no detection) — `lib/rules_inline/newline.js:[23]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2023-25166** (CWE-1333, no detection) — `lib/index.js:[16]`
  - vygl fired 14 finding(s) from 5 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2023-43646** (CWE-1333, no detection) — `index.js:[15]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2023-4316** (CWE-1333, no detection) — `src/types.ts:[568]`
  - vygl fired 37 finding(s) from 6 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2024-4067** (CWE-1333, no detection) — `index.js:[448]`
  - vygl fired 17 finding(s) from 8 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2025-5889** (CWE-1333, no detection) — `index.js:[157]`
  - vygl fired 9 finding(s) from 4 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2025-5891** (CWE-1333, no detection) — `lib/tools/Config.js:[203]`
  - vygl fired 6 finding(s) from 5 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2026-24001** (CWE-1333, no detection) — `src/patch/parse.ts:[77]`
  - vygl fired 18 finding(s) from 6 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2026-83606** (CWE-1333, no detection) — `lib/grammar.js:[261]`
  - vygl fired 10 finding(s) from 3 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2026-45617** (CWE-1333, no detection) — `src/filters/html.ts:[48]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**

## javascript · prototype-pollution — 11 missed

- **CVE-2023-26136** (CWE-1321, no detection) — `lib/memstore.js:[42, 114, 117, 119, 149]`
  - vygl fired 11 finding(s) from 2 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2026-85063** (CWE-1321, no detection) — `packages/csv-parse/lib/api/index.js:[600, 608]`
  - vygl fired 26 finding(s) from 3 rule(s) in this file; right-CWE rules present: mass-assignment-audit
- **CVE-2026-84368** (CWE-1321, SHAPE-MATCH) — `lib/messages.js:[54, 62, 67, 160, 168, 173]`
  - vygl fired 12 finding(s) from 2 rule(s) in this file; right-CWE rules present: mass-assignment-audit
- **CVE-2026-73088** (CWE-1321, no detection) — `node.js:[224, 227, 229, 230, 232]`
  - vygl fired 37 finding(s) from 9 rule(s) in this file; right-CWE rules present: mass-assignment-audit
- **CVE-2022-46175** (CWE-1321, no detection) — `lib/parse.js:[50, 976]`
  - note: key comes from the parsed JSON5 text
  - vygl fired 5 finding(s) from 2 rule(s) in this file; right-CWE rules present: mass-assignment-audit
- **CVE-2023-0842** (CWE-1321, no detection) — `lib/parser.js:[144, 151, 229, 244, 261]`
  - note: every parsed XML node/attribute bag is a plain object, then written with element and attribute names
  - vygl fired 7 finding(s) from 3 rule(s) in this file; right-CWE rules present: mass-assignment-audit
- **CVE-2021-23518** (CWE-1321, no detection) — `lib/index.js:[30, 38, 39]`
  - vygl fired 2 finding(s) from 1 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2021-26920** (CWE-1321, no detection) — `src/xmlparser/xmlNode.js:[11, 15, 17]`
  - vygl fired 21 finding(s) from 4 rule(s) in this file; right-CWE rules present: mass-assignment-audit
- **CVE-2022-24999** (CWE-1321, no detection) — `lib/parse.js:[72]`
  - vygl fired 9 finding(s) from 4 rule(s) in this file; right-CWE rules present: proto-pollution-extra-sources-audit, proto-pollution-merge-audit
- **CVE-2025-57324** (CWE-1321, no detection) — `src/SingleInstanceStateController.ts:[7, 23]`
  - vygl fired 3 finding(s) from 1 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2025-64718** (CWE-1321, no detection) — `lib/js-yaml/loader.js:[281, 337]`
  - vygl fired 102 finding(s) from 6 rule(s) in this file; right-CWE rules present: prototype-pollution-audit

## javascript · xss — 10 missed

- **CVE-2024-43796** (CWE-79, no detection) — `lib/response.js:[972]`
  - vygl fired 34 finding(s) from 14 rule(s) in this file; right-CWE rules present: reflected-xss-ctx-body-audit
- **CVE-2024-43799** (CWE-79, no detection) — `index.js:[485, 486]`
  - vygl fired 37 finding(s) from 9 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2024-43800** (CWE-79, no detection) — `index.js:[198, 199]`
  - vygl fired 7 finding(s) from 3 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2024-11831** (CWE-79, no detection) — `index.js:[261]`
  - vygl fired 4 finding(s) from 4 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2026-61824** (CWE-79, no detection) — `src/extractors/substack.ts:[181, 186]`
  - vygl fired 28 finding(s) from 7 rule(s) in this file; right-CWE rules present: setattribute-event-handler, setattribute-url-untrusted-audit
- **CVE-2026-68921** (CWE-79, no detection) — `packages/@dicebear/core/src/utils/svg.ts:[79]`
  - note: rotate/fontSize/fontWeight options pasted into SVG attributes unescaped
  - vygl fired 1 finding(s) from 1 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2026-55090** (CWE-79, no detection) — `src/node/utils/ExportHtml.ts:[66]`
  - vygl fired 32 finding(s) from 4 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2021-41184** (CWE-79, no detection) — `ui/position.js:[151]`
  - vygl fired 6 finding(s) from 3 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2021-39199** (CWE-79, no detection) — `index.js:[36, 42]`
  - vygl fired 2 finding(s) from 1 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2022-0437** (CWE-79, no detection) — `client/karma.js:[242]`
  - vygl fired 12 finding(s) from 2 rule(s) in this file; right-CWE rules present: **none**

## python · path-traversal — 10 missed

- **CVE-2026-9856** (CWE-22, SHAPE-MATCH) — `src/transformers/processing_utils.py:[1148, 1149]`
  - vygl fired 3 finding(s) from 1 rule(s) in this file; right-CWE rules present: resolver-path-traversal
- **CVE-2024-23334** (CWE-22, no detection) — `aiohttp/web_urldispatcher.py:[643, 644, 645]`
  - vygl fired 1 finding(s) from 1 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2023-51232** (CWE-22, no detection) — `python_modules/dagster/dagster/_core/storage/local_compute_log_manager.py:[229]`
  - vygl fired 2 finding(s) from 2 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2025-47273** (CWE-22, no detection) — `setuptools/package_index.py:[830]`
  - note: name derived from the package index URL
  - vygl fired 6 finding(s) from 3 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2024-27318** (CWE-22, no detection) — `onnx/external_data_helper.py:[41, 42, 44]`
  - vygl fired 2 finding(s) from 1 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2026-27641** (CWE-22, no detection) — `src/flask_uploads/flask_uploads.py:[313, 325, 328, 336, 337]`
  - vygl fired 1 finding(s) from 1 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2021-40978** (CWE-22, no detection) — `mkdocs/livereload/__init__.py:[187, 189]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2021-43775** (CWE-22, SHAPE-MATCH) — `aim/web/api/views.py:[12, 16]`
  - vygl fired 2 finding(s) from 1 rule(s) in this file; right-CWE rules present: path-traversal-fileresponse
- **CVE-2023-29159** (CWE-22, no detection) — `starlette/staticfiles.py:[172]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2023-32309** (CWE-22, no detection) — `pymdownx/snippets.py:[162]`
  - vygl fired 3 finding(s) from 2 rule(s) in this file; right-CWE rules present: **none**

## go · path-traversal — 9 missed

- **CVE-2026-52832** (CWE-22, SHAPE-MATCH) — `pkg/processor/build/builder.go:[654, 657]`
  - vygl fired 12 finding(s) from 4 rule(s) in this file; right-CWE rules present: fileread
- **CVE-2026-59832** (CWE-22, no detection) — `kernel/server/serve.go:[420, 421]`
  - vygl fired 15 finding(s) from 8 rule(s) in this file; right-CWE rules present: fileread, path-traversal
- **CVE-2026-52813** (CWE-23, no detection) — `internal/repox/repox.go:[52, 58]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2026-47680** (CWE-23, SHAPE-MATCH) — `internal/controller/bucket_controller.go:[755]`
  - vygl fired 3 finding(s) from 1 rule(s) in this file; right-CWE rules present: fileread
- **CVE-2026-64679** (CWE-22, no detection) — `server/events/working_dir.go:[817, 821, 850]`
  - vygl fired 1 finding(s) from 1 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2026-50553** (CWE-22, no detection) — `backend/cli/migrate.go:[187]`
  - vygl fired 9 finding(s) from 1 rule(s) in this file; right-CWE rules present: fileread
- **CVE-2023-27475** (CWE-22, SHAPE-MATCH) — `fsutil/operate.go:[320, 334]`
  - vygl fired 8 finding(s) from 5 rule(s) in this file; right-CWE rules present: fileread, ziparchive
- **CVE-2023-28105** (CWE-22, SHAPE-MATCH) — `zip/unzip.go:[30, 49]`
  - vygl fired 8 finding(s) from 3 rule(s) in this file; right-CWE rules present: fileread, ziparchive
- **CVE-2025-53632** (CWE-22, SHAPE-MATCH) — `pkg/scenario/io.go:[53, 86]`
  - vygl fired 11 finding(s) from 5 rule(s) in this file; right-CWE rules present: fileread, ziparchive

## python · xss — 9 missed

- **CVE-2024-21520** (CWE-79, no detection) — `rest_framework/templatetags/rest_framework.py:[325]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2024-27306** (CWE-79, no detection) — `aiohttp/web_urldispatcher.py:[711, 728, 729, 730]`
  - vygl fired 1 finding(s) from 1 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2023-27494** (CWE-79, no detection) — `lib/streamlit/components/v1/components.py:[317, 330]`
  - vygl fired 1 finding(s) from 1 rule(s) in this file; right-CWE rules present: write-reflected-xss
- **CVE-2026-75526** (CWE-79, no detection) — `cms/plugin_rendering.py:[601]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2026-59926** (CWE-79, no detection) — `src/mistune/directives/admonition.py:[67]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2026-73262** (CWE-79, no detection) — `prowler/lib/outputs/html/html.py:[77, 86, 87]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2026-34231** (CWE-79, no detection) — `slippers/templatetags/slippers.py:[182]`
  - note: joined and returned through mark_safe() by AttrsNode
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2026-42150** (CWE-79, no detection) — `wlc/main.py:[250, 269]`
  - vygl fired 1 finding(s) from 1 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2026-43979** (CWE-79, no detection) — `src/local_deep_research/web/services/pdf_service.py:[172, 176]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**

## java · deserialization — 8 missed

- **CVE-2026-33439** (CWE-502, no detection) — `jato-shaded/src/main/java/com/iplanet/jato/util/Encoder.java:[123, 125, 128]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2026-40473** (CWE-502, no detection) — `components/camel-mina/src/main/java/org/apache/camel/component/mina/MinaConverter.java:[62]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2026-41855** (CWE-502, no detection) — `spring-jms/src/main/java/org/springframework/jms/support/converter/MappingJackson2MessageConverter.java:[465]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2026-33701** (CWE-502, no detection) — `instrumentation/rmi/javaagent/src/main/java/io/opentelemetry/javaagent/instrumentation/rmi/context/ContextPayload.java:[47, 61]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2023-42809** (CWE-502, no detection) — `redisson/src/main/java/org/redisson/codec/SerializationCodec.java:[54]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2023-39010** (CWE-502, no detection) — `main/boofcv-io/src/main/java/boofcv/io/calibration/CalibrationIO.java:[128]`
  - vygl fired 46 finding(s) from 7 rule(s) in this file; right-CWE rules present: snakeyaml-unsafe-load
- **CVE-2024-28213** (CWE-502, no detection) — `ngrinder-core/src/main/java/net/grinder/communication/Connector.java:[199]`
  - vygl fired 2 finding(s) from 2 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2026-44795** (CWE-502, no detection) — `kork/kork-secrets/src/main/java/com/netflix/spinnaker/kork/secrets/engines/AbstractStorageSecretEngine.java:[115]`
  - vygl fired 1 finding(s) from 1 rule(s) in this file; right-CWE rules present: **none**

## javascript · path-traversal — 8 missed

- **CVE-2024-12905** (CWE-22, no detection) — `index.js:[219, 226, 228]`
  - vygl fired 17 finding(s) from 6 rule(s) in this file; right-CWE rules present: fs-path-traversal-audit, path-traversal-koa-send-audit, sendfile-path-traversal-audit
- **CVE-2025-48387** (CWE-22, SHAPE-MATCH) — `index.js:[169, 231, 233, 321]`
  - vygl fired 18 finding(s) from 6 rule(s) in this file; right-CWE rules present: fs-path-traversal-audit, path-traversal-koa-send-audit, sendfile-path-traversal-audit
- **CVE-2026-59149** (CWE-22, no detection) — `packages/commons-server/src/libs/server/server.ts:[2336, 2355, 2362]`
  - vygl fired 110 finding(s) from 13 rule(s) in this file; right-CWE rules present: express-path-traversal-audit, path-traversal-fs-audit, route-handler-path-traversal-audit
- **CVE-2024-29180** (CWE-22, no detection) — `src/utils/getFilenameFromUrl.js:[89, 94]`
  - note: pathname is the request URL minus the publicPath prefix
  - vygl fired 2 finding(s) from 2 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2026-63667** (CWE-22, no detection) — `packages/import-export/lib/formats/gzip.js:[46]`
  - vygl fired 23 finding(s) from 8 rule(s) in this file; right-CWE rules present: fs-path-traversal-audit, multer-filename-traversal-audit, path-traversal-koa-send-audit, sendfile-path-traversal-audit, zip-slip-path-traversal-audit
- **CVE-2026-54732** (CWE-22, SHAPE-MATCH) — `index.js:[14, 52, 64, 77]`
  - note: fileName straight off the caller-supplied options
  - vygl fired 16 finding(s) from 7 rule(s) in this file; right-CWE rules present: fs-path-traversal-audit, multer-filename-traversal-audit, path-traversal-koa-send-audit, sendfile-path-traversal-audit, zip-slip-path-traversal-audit
- **CVE-2023-39584** (CWE-22, no detection) — `lib/plugins/tag/include_code.ts:[50, 57]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2025-67898** (CWE-36, SHAPE-MATCH) — `packages/mjml-parser-xml/src/index.js:[68, 71, 123, 132]`
  - vygl fired 27 finding(s) from 12 rule(s) in this file; right-CWE rules present: fs-path-traversal-audit, multer-filename-traversal-audit, path-traversal-koa-send-audit, sendfile-path-traversal-audit

## javascript · code-injection — 8 missed

- **CVE-2024-21534** (CWE-94, SHAPE-MATCH) — `src/jsonpath-node.js:[5, 7]`
  - vygl fired 11 finding(s) from 4 rule(s) in this file; right-CWE rules present: vm-code-injection-audit
- **CVE-2024-21511** (CWE-94, no detection) — `lib/parsers/text_parser.js:[51, 57]`
  - vygl fired 5 finding(s) from 2 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2024-4367** (CWE-94, no detection) — `src/display/font_loader.js:[454, 457]`
  - vygl fired 254 finding(s) from 11 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2022-29078** (CWE-94, no detection) — `lib/ejs.js:[590]`
  - vygl fired 39 finding(s) from 8 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2021-23337** (CWE-94, no detection) — `lodash.js:[14866, 14875, 14894]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2021-21353** (CWE-94, no detection) — `packages/pug-code-gen/index.js:[455, 507]`
  - vygl fired 3 finding(s) from 2 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2024-54152** (CWE-94, no detection) — `lib/parse.js:[1694]`
  - vygl fired 9 finding(s) from 3 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2024-51757** (CWE-94, no detection) — `packages/happy-dom/src/fetch/utilities/SyncFetchScriptBuilder.ts:[46]`
  - vygl fired 1 finding(s) from 1 rule(s) in this file; right-CWE rules present: **none**

## php · sql-injection — 8 missed

- **CVE-2026-33770** (CWE-89, no detection) — `objects/category.php:[229, 231, 233, 234]`
  - vygl fired 54 finding(s) from 2 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2022-0153** (CWE-89, no detection) — `src/Backend/Modules/FormBuilder/Engine/Model.php:[156, 157]`
  - vygl fired 12 finding(s) from 2 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2022-0224** (CWE-89, no detection) — `htdocs/compta/sociales/list.php:[209]`
  - vygl fired 28 finding(s) from 6 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2023-1545** (CWE-89, no detection) — `api/Model/AuthModel.php:[45, 58]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2023-2338** (CWE-89, no detection) — `bundles/AdminBundle/Controller/Admin/Asset/AssetController.php:[2186]`
  - vygl fired 44 finding(s) from 10 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2024-27299** (CWE-89, no detection) — `phpmyfaq/src/phpMyFAQ/News.php:[289, 335]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2025-54119** (CWE-89, no detection) — `drivers/adodb-sqlite3.inc.php:[171, 225, 227]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2025-46337** (CWE-89, no detection) — `drivers/adodb-postgres64.inc.php:[141]`
  - vygl fired 1 finding(s) from 1 rule(s) in this file; right-CWE rules present: **none**

## java · xxe — 7 missed

- **CVE-2026-54079** (CWE-611, no detection) — `validation-model/src/main/java/org/verapdf/gf/model/impl/pd/GFPDAcroForm.java:[107]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2026-54640** (CWE-611, no detection) — `agent/src/main/java/org/openremote/agent/protocol/knx/KNXProtocol.java:[226, 233, 249]`
  - vygl fired 1 finding(s) from 1 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2026-40998** (CWE-611, no detection) — `spring-xml/src/main/java/org/springframework/xml/xpath/Jaxp13XPathTemplate.java:[192, 224]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2025-65482** (CWE-611, no detection) — `document/fr.opensagres.xdocreport.document/src/main/java/fr/opensagres/xdocreport/document/preprocessor/sax/SAXXDocPreprocessor.java:[58]`
  - vygl fired 1 finding(s) from 1 rule(s) in this file; right-CWE rules present: xmlrdr
- **CVE-2021-23792** (CWE-611, no detection) — `imageio/imageio-metadata/src/main/java/com/twelvemonkeys/imageio/metadata/xmp/XMPReader.java:[70, 71]`
  - vygl fired 1 finding(s) from 1 rule(s) in this file; right-CWE rules present: documentbuilderfactory-xxe
- **CVE-2022-0219** (CWE-611, no detection) — `jadx-core/src/main/java/jadx/core/export/ExportGradleProject.java:[142]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2025-27136** (CWE-611, no detection) — `local-s3-rest/src/main/java/com/robothy/s3/rest/LocalS3.java:[123]`
  - vygl fired 5 finding(s) from 5 rule(s) in this file; right-CWE rules present: **none**

## python · sql-injection — 7 missed

- **CVE-2026-55509** (CWE-89, SHAPE-MATCH) — `wsgidav/samples/mysql_dav_provider.py:[230, 339, 376]`
  - vygl fired 11 finding(s) from 4 rule(s) in this file; right-CWE rules present: hardcoded-sql-expression
- **CVE-2025-55156** (CWE-89, SHAPE-MATCH) — `src/pyload/core/database/file_database.py:[270, 271]`
  - vygl fired 1 finding(s) from 1 rule(s) in this file; right-CWE rules present: hardcoded-sql-expression
- **CVE-2024-5225** (CWE-89, no detection) — `litellm/proxy/proxy_server.py:[8699, 8700, 8706]`
  - note: sql_query built by concatenating api_key
  - vygl fired 48 finding(s) from 13 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2022-41892** (CWE-89, no detection) — `arches/app/models/concept.py:[514, 550, 596]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2025-24793** (CWE-89, no detection) — `src/snowflake/connector/pandas_tools.py:[88, 150]`
  - vygl fired 3 finding(s) from 1 rule(s) in this file; right-CWE rules present: hardcoded-sql-expression
- **CVE-2026-21892** (CWE-89, no detection) — `parsl/monitoring/visualization/views.py:[146, 171, 172]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2026-33545** (CWE-89, SHAPE-MATCH) — `mobsf/MobSF/utils.py:[553, 557]`
  - vygl fired 11 finding(s) from 8 rule(s) in this file; right-CWE rules present: hardcoded-sql-expression

## csharp · path-traversal — 6 missed

- **CVE-2026-48798** (CWE-22, no detection) — `src/Renci.SshNet/ScpClient.cs:[899, 926]`
  - note: filename is the server-supplied SCP D/C record name
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2026-53598** (CWE-22, SHAPE-MATCH) — `runtime/csharp/Prompty.Core/ReferenceResolver.cs:[105, 110]`
  - vygl fired 6 finding(s) from 4 rule(s) in this file; right-CWE rules present: path-traversal-file-result-audit, pathtraversal-audit
- **CVE-2024-28698** (CWE-22, no detection) — `Source/Csla/Reflection/MethodCaller.cs:[255]`
  - vygl fired 16 finding(s) from 2 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2023-30626** (CWE-22, SHAPE-MATCH) — `MediaBrowser.Controller/ClientEvent/ClientEventLogger.cs:[24, 25, 26]`
  - note: fileName interpolates the
  - vygl fired 3 finding(s) from 3 rule(s) in this file; right-CWE rules present: path-traversal-file-result-audit, path-traversal-zip-slip-audit, pathtraversal-audit
- **CVE-2021-23407** (CWE-22, SHAPE-MATCH) — `elFinder.Net.Core/elFinder.Net.Drivers.FileSystem/Helpers/PathHelper.cs:[7, 9]`
  - note: paths[1] is the client-supplied target name
  - vygl fired 1 finding(s) from 1 rule(s) in this file; right-CWE rules present: path-traversal-directory-ops-audit
- **GHSA-6q65-j4jw-9cg8** (CWE-22, no detection) — `src/Framework/Framework/ResourceManagement/LocalResourceUrlManager.cs:[103]`
  - note: name comes straight from the resource URL
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**

## go · sql-injection — 5 missed

- **CVE-2026-72811** (CWE-89, no detection) — `kernel/model/backlink.go:[980, 998, 1001]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2026-8462** (CWE-89, no detection) — `openmeter/streaming/clickhouse/utils_query.go:[15]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2023-30625** (CWE-89, SHAPE-MATCH) — `router/failed-events-manager.go:[97, 98, 99]`
  - vygl fired 18 finding(s) from 4 rule(s) in this file; right-CWE rules present: concat-query, concat-sqli, prepare-dynamic, sprintf-query
- **CVE-2025-48949** (CWE-89, no detection) — `persistence/artist_repository.go:[132]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2025-54379** (CWE-89, SHAPE-MATCH) — `internal/pkg/store/sql/sqlTs.go:[42, 162]`
  - vygl fired 16 finding(s) from 3 rule(s) in this file; right-CWE rules present: concat-sqli, prepare-dynamic, sprintf-query

## java · sql-injection — 5 missed

- **CVE-2026-76904** (CWE-89, no detection) — `modules/plugin/jdbc/jdbc-postgis/src/main/java/org/geotools/data/postgis/FilterToSqlHelper.java:[803]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **GHSA-cgfv-jrfp-2r7v** (CWE-89, no detection) — `manager/src/main/java/org/openremote/manager/datapoint/AssetDatapointService.java:[338, 339, 343, 344]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2025-62728** (CWE-89, no detection) — `standalone-metastore/metastore-server/src/main/java/org/apache/hadoop/hive/metastore/MetaStoreDirectSql.java:[3246, 3248, 3251, 3273, 3276]`
  - vygl fired 8 finding(s) from 6 rule(s) in this file; right-CWE rules present: action-param-sql-injection-audit, session-dowork-statement-injection, session-dowork-statement-injection-audit, statement-sqli-audit
- **CVE-2022-31197** (CWE-89, no detection) — `pgjdbc/src/main/java/org/postgresql/jdbc/PgResultSet.java:[1421, 1431]`
  - vygl fired 3 finding(s) from 1 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2022-4963** (CWE-89, SHAPE-MATCH) — `tenant/src/main/java/org/folio/spring/tenant/hibernate/HibernateSchemaService.java:[181, 182]`
  - vygl fired 24 finding(s) from 6 rule(s) in this file; right-CWE rules present: action-param-sql-injection-audit, session-dowork-statement-injection, session-dowork-statement-injection-audit, sql-string-format, statement-sqli-audit

## java · path-traversal — 5 missed

- **CVE-2026-55552** (CWE-22, no detection) — `yamcs-core/src/main/java/org/yamcs/http/StaticFileHandler.java:[108]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2026-43975** (CWE-22, SHAPE-MATCH) — `wicket-core/src/main/java/org/apache/wicket/markup/html/form/upload/resource/FolderUploadsFileManager.java:[66, 70, 81]`
  - vygl fired 5 finding(s) from 4 rule(s) in this file; right-CWE rules present: action-param-path-traversal-audit, fileupload-filename-path-traversal-audit, path-traversal-file-audit, spotbugspathtraversalabsolute-audit
- **CVE-2025-48977** (CWE-23, no detection) — `modules/core/src/main/java/org/apache/ignite/internal/processors/rest/handlers/log/GridLogCommandHandler.java:[123, 124]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2024-42499** (CWE-22, no detection) — `src/fitnesse/responders/testHistory/HistoryComparerResponder.java:[85, 86]`
  - vygl fired 1 finding(s) from 1 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2024-25125** (CWE-22, SHAPE-MATCH) — `digdag-core/src/main/java/io/digdag/core/log/LocalFileLogServerFactory.java:[125]`
  - vygl fired 10 finding(s) from 4 rule(s) in this file; right-CWE rules present: action-param-path-traversal-audit, fileupload-filename-path-traversal-audit, path-traversal-file-audit, spotbugspathtraversalabsolute-audit

## javascript · command-injection — 5 missed

- **CVE-2024-56334** (CWE-78, SHAPE-MATCH) — `lib/network.js:[403, 404]`
  - vygl fired 33 finding(s) from 4 rule(s) in this file; right-CWE rules present: child-process-command-injection-audit
- **CVE-2026-55849** (CWE-78, SHAPE-MATCH) — `src/npmRunner.ts:[95]`
  - vygl fired 8 finding(s) from 4 rule(s) in this file; right-CWE rules present: child-process-command-injection-audit, gssp-context-injection-audit, route-handler-command-injection-audit
- **CVE-2026-41501** (CWE-77, SHAPE-MATCH) — `npm/install.js:[130, 136, 150, 162]`
  - vygl fired 13 finding(s) from 6 rule(s) in this file; right-CWE rules present: child-process-command-injection-audit, command-injection-audit
- **CVE-2022-29256** (CWE-78, no detection) — `lib/libvips.js:[68]`
  - vygl fired 5 finding(s) from 5 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2025-64756** (CWE-78, no detection) — `src/bin.mts:[271]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**

## python · xxe — 5 missed

- **CVE-2025-6984** (CWE-611, SHAPE-MATCH) — `libs/community/langchain_community/document_loaders/evernote.py:[146, 147]`
  - vygl fired 3 finding(s) from 3 rule(s) in this file; right-CWE rules present: lxml-imported-parse-fromstring
- **CVE-2023-45139** (CWE-611, SHAPE-MATCH) — `Lib/fontTools/subset/svg.py:[215, 219, 224]`
  - vygl fired 1 finding(s) from 1 rule(s) in this file; right-CWE rules present: lxml-imported-parse-fromstring
- **CVE-2025-46726** (CWE-611, SHAPE-MATCH) — `langroid/agent/xml_tool_message.py:[52, 53]`
  - vygl fired 2 finding(s) from 2 rule(s) in this file; right-CWE rules present: etree, lxml-imported-parse-fromstring
- **CVE-2023-26043** (CWE-611, SHAPE-MATCH) — `geonode/geoserver/helpers.py:[241, 381]`
  - note: sld is the uploaded style document
  - vygl fired 15 finding(s) from 9 rule(s) in this file; right-CWE rules present: lxml-imported-parse-fromstring, taint-request-to-xml-parse, xml-xxe-parse
- **CVE-2024-6961** (CWE-611, SHAPE-MATCH) — `guardrails/schema/rail_schema.py:[353, 354]`
  - vygl fired 7 finding(s) from 2 rule(s) in this file; right-CWE rules present: etree, etree-imported-fromstring-parse

## cpp · buffer-overflow — 4 missed

- **CVE-2025-64031** (CWE-122, SHAPE-MATCH) — `libarchive/archive_write_add_filter_gzip.c:[244, 245, 246]`
  - vygl fired 19 finding(s) from 7 rule(s) in this file; right-CWE rules present: insecure-api-strcpy-strcat, interesting-api-calls
- **CVE-2026-71979** (CWE-121, SHAPE-MATCH) — `libs/indicore/lilxml.cpp:[1086, 1155]`
  - vygl fired 17 finding(s) from 2 rule(s) in this file; right-CWE rules present: unsafe-c-string-functions
- **CVE-2024-22087** (CWE-121, SHAPE-MATCH) — `main.c:[80, 81]`
  - note: uri is the raw HTTP request target
  - vygl fired 21 finding(s) from 7 rule(s) in this file; right-CWE rules present: insecure-api-sprintf-vsprintf, interesting-api-calls, sprintf-unbounded, write-into-stack-buffer
- **CVE-2024-22667** (CWE-121, SHAPE-MATCH) — `src/map.c:[3117, 3118, 3119]`
  - vygl fired 47 finding(s) from 6 rule(s) in this file; right-CWE rules present: insecure-api-sprintf-vsprintf, interesting-api-calls, sprintf-unbounded

## java · unsafe-reflection — 4 missed

- **CVE-2026-63337** (CWE-470, no detection) — `src/main/java/com/rabbitmq/tools/jsonrpc/ProcedureDescription.java:[122]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2026-62379** (CWE-470, no detection) — `openam-core/src/main/java/com/sun/identity/authentication/share/AuthXMLUtils.java:[1612]`
  - vygl fired 3 finding(s) from 2 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2026-46718** (CWE-470, SHAPE-MATCH) — `core/src/main/java/org/apache/calcite/model/ModelHandler.java:[149, 279]`
  - vygl fired 2 finding(s) from 2 rule(s) in this file; right-CWE rules present: reflection-class-from-input
- **CVE-2026-25526** (CWE-470, no detection) — `src/main/java/com/hubspot/jinjava/lib/tag/ForTag.java:[250]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**

## javascript · ssrf — 4 missed

- **CVE-2024-34351** (CWE-918, no detection) — `packages/next/src/server/app-render/action-handler.ts:[182, 185, 186]`
  - vygl fired 25 finding(s) from 10 rule(s) in this file; right-CWE rules present: gssp-context-injection-audit, httpservice-ssrf-audit, node-http-ssrf-audit, open-redirect-untrusted-audit, route-handler-ssrf-audit
- **CVE-2026-63004** (CWE-918, SHAPE-MATCH) — `src/lib/addons/addon.ts:[64]`
  - vygl fired 8 finding(s) from 3 rule(s) in this file; right-CWE rules present: node-http-ssrf-audit, route-handler-ssrf-audit
- **CVE-2022-35949** (CWE-918, no detection) — `index.js:[56]`
  - vygl fired 7 finding(s) from 5 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2024-39338** (CWE-918, no detection) — `lib/adapters/http.js:[232]`
  - vygl fired 41 finding(s) from 5 rule(s) in this file; right-CWE rules present: **none**

## javascript · sql-injection — 4 missed

- **CVE-2026-54658** (CWE-89, no detection) — `packages/clickhouse/src/core/utils.ts:[8]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2026-47720** (CWE-89, SHAPE-MATCH) — `server/runtime/storage/tdengine/index.js:[11, 64, 65]`
  - vygl fired 23 finding(s) from 8 rule(s) in this file; right-CWE rules present: raw-query-injection-audit, raw-query-string-injection-audit, request-query-injection-audit, sql-injection-audit, typeorm-raw-query-injection-audit
- **CVE-2018-25066** (CWE-89, no detection) — `src/lib/sqlBuilder.js:[8, 14, 23, 32, 37]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2025-29189** (CWE-89, SHAPE-MATCH) — `packages/components/nodes/recordmanager/PostgresRecordManager/PostgresRecordManager.ts:[209, 217, 218, 219, 220]`
  - vygl fired 50 finding(s) from 6 rule(s) in this file; right-CWE rules present: gssp-context-injection-audit, query-injection-audit, raw-query-injection-audit, route-handler-sql-injection-audit

## python · template-injection — 4 missed

- **CVE-2026-37004** (CWE-1336, no detection) — `litellm/integrations/dotprompt/prompt_manager.py:[62, 63, 64]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2026-46439** (CWE-1336, no detection) — `trestle/core/commands/author/jinja.py:[321, 322, 328, 329]`
  - vygl fired 1 finding(s) from 1 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2021-4315** (CWE-1336, SHAPE-MATCH) — `psiturk/experiment.py:[383, 409, 743]`
  - vygl fired 9 finding(s) from 6 rule(s) in this file; right-CWE rules present: render-template-string-ssti
- **CVE-2024-41950** (CWE-1336, SHAPE-MATCH) — `haystack/components/builders/chat_prompt_builder.py:[197]`
  - vygl fired 2 finding(s) from 1 rule(s) in this file; right-CWE rules present: template-injection-jinja

## python · ssrf — 4 missed

- **CVE-2026-35187** (CWE-918, no detection) — `src/pyload/core/api/__init__.py:[588, 589]`
  - note: url comes straight from the parse_urls API parameter
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2024-1183** (CWE-918, SHAPE-MATCH) — `gradio/routes.py:[436, 437, 438]`
  - vygl fired 9 finding(s) from 4 rule(s) in this file; right-CWE rules present: open-redirect
- **CVE-2026-32871** (CWE-918, no detection) — `src/fastmcp/utilities/openapi/director.py:[213]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2026-42352** (CWE-918, SHAPE-MATCH) — `pygeoapi/process/manager/base.py:[487, 496, 503]`
  - vygl fired 7 finding(s) from 3 rule(s) in this file; right-CWE rules present: ssrf-redirect-to-user-host

## ruby · command-injection — 4 missed

- **CVE-2026-0980** (CWE-78, no detection) — `lib/rubyipmi.rb:[150]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2025-53623** (CWE-78, no detection) — `lib/job-iteration/csv_enumerator.rb:[62]`
  - vygl fired 1 finding(s) from 1 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2023-28102** (CWE-78, no detection) — `lib/discordrb/voice/encoder.rb:[80, 81, 90, 91]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2024-42360** (CWE-77, no detection) — `lib/sequenceserver/database.rb:[40, 42, 44]`
  - vygl fired 3 finding(s) from 1 rule(s) in this file; right-CWE rules present: **none**

## cpp · format-string — 3 missed

- **CVE-2026-68553** (CWE-134, SHAPE-MATCH) — `src/apps/relay/hiredis_libevent2.c:[202, 203, 210]`
  - vygl fired 16 finding(s) from 9 rule(s) in this file; right-CWE rules present: format-string-bugs, strncpy-missing-nul
- **CVE-2022-4639** (CWE-134, no detection) — `probe.c:[119]`
  - note: str is the hexdump of attacker-controlled packet bytes, used as the format
  - vygl fired 12 finding(s) from 5 rule(s) in this file; right-CWE rules present: sprintf-unbounded
- **CVE-2023-48221** (CWE-134, no detection) — `src/sdp/bundle.c:[205]`
  - vygl fired 2 finding(s) from 2 rule(s) in this file; right-CWE rules present: **none**

## csharp · zip-slip — 3 missed

- **CVE-2026-44788** (CWE-22, SHAPE-MATCH) — `src/SharpCompress/Archives/IArchiveExtensions.cs:[50, 59]`
  - vygl fired 8 finding(s) from 4 rule(s) in this file; right-CWE rules present: path-traversal-directory-ops-audit, pathtraversal-audit
- **CVE-2024-48510** (CWE-22, no detection) — `src/Zip/ZipEntry.Extract.cs:[1386, 1388, 1391]`
  - vygl fired 20 finding(s) from 6 rule(s) in this file; right-CWE rules present: path-traversal-directory-ops-audit, path-traversal-file-result-audit, path-traversal-zip-slip-audit, pathtraversal-audit
- **CVE-2021-23415** (CWE-22, no detection) — `elFinder.AspNet/Drivers/FileSystem/FileSystemDriver.cs:[229, 230]`
  - vygl fired 58 finding(s) from 8 rule(s) in this file; right-CWE rules present: path-traversal-directory-ops-audit, path-traversal-file-result-audit, path-traversal-zip-slip, pathtraversal-audit

## csharp · weak-crypto — 3 missed

- **CVE-2026-50268** (CWE-327, no detection) — `src/Configuration/src/Encryption/Cryptography/RsaKeyStoreDecryptor.cs:[43]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2021-4248** (CWE-330, no detection) — `DNS/Protocol/Request.cs:[9, 44]`
  - vygl fired 2 finding(s) from 2 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2025-49015** (CWE-297, no detection) — `src/Couchbase/Core/IO/Authentication/X509/CertificateFactory.cs:[101, 103]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**

## java · ssrf — 3 missed

- **CVE-2026-22742** (CWE-918, no detection) — `models/spring-ai-bedrock-converse/src/main/java/org/springframework/ai/bedrock/converse/BedrockProxyChatModel.java:[581, 582, 583, 597]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **GHSA-68r5-9hpg-7qw9** (CWE-918, no detection) — `opendj-dsml-servlet/src/main/java/org/opends/dsml/protocol/ByteStringUtility.java:[58]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2022-41401** (CWE-918, no detection) — `main/src/com/google/refine/importing/ImportingUtilities.java:[262, 263]`
  - vygl fired 51 finding(s) from 10 rule(s) in this file; right-CWE rules present: **none**

## php · xss — 3 missed

- **CVE-2026-52881** (CWE-79, no detection) — `admin/install.php:[767, 770]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2026-62944** (CWE-79, no detection) — `print_all_bug_page_word.php:[474, 489, 492]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2025-64049** (CWE-79, no detection) — `redaxo/src/addons/mediapool/pages/media.list.php:[125]`
  - vygl fired 1 finding(s) from 1 rule(s) in this file; right-CWE rules present: **none**

## php · xxe — 3 missed

- **CVE-2025-47778** (CWE-611, no detection) — `src/Sulu/Bundle/MediaBundle/FileInspector/SvgFileInspector.php:[60]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2023-38490** (CWE-611, no detection) — `src/Toolkit/Xml.php:[274]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2025-48882** (CWE-611, no detection) — `src/Math/Reader/MathML.php:[38]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**

## python · hardcoded-secret — 3 missed

- **CVE-2026-57147** (CWE-798, no detection) — `src/praisonai-platform/praisonai_platform/services/auth_service.py:[26]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2021-40494** (CWE-798, no detection) — `app/__metadata__.py:[31]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2024-3408** (CWE-798, no detection) — `dtale/app.py:[323]`
  - vygl fired 7 finding(s) from 5 rule(s) in this file; right-CWE rules present: **none**

## csharp · sql-injection — 2 missed

- **CVE-2026-45288** (CWE-89, no detection) — `src/Marten/Linq/SqlGeneration/Filters/FullTextWhereFragment.cs:[30]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2024-39677** (CWE-89, no detection) — `src/NHibernate/Type/AbstractStringType.cs:[139]`
  - note: ObjectToSQLString builds a SQL literal by concatenation
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**

## csharp · xss — 2 missed

- **CVE-2025-48377** (CWE-79, no detection) — `DNN Platform/Library/ExtensionPoints/ToolBarButtonRenderer.cs:[32, 35, 38, 39]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2022-0159** (CWE-79, no detection) — `src/OrchardCore.Modules/OrchardCore.Contents/Views/Admin/Create.cshtml:[13]`
  - vygl fired 52 finding(s) from 12 rule(s) in this file; right-CWE rules present: **none**

## csharp · deserialization — 2 missed

- **CVE-2021-23758** (CWE-502, no detection) — `AjaxPro/JSON/JavaScriptDeserializer.cs:[215]`
  - note: type is resolved from the client-supplied JSON __type field
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2022-23535** (CWE-502, no detection) — `LiteDB/Client/Mapper/BsonMapper.Deserialize.cs:[170]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**

## csharp · code-injection — 2 missed

- **CVE-2026-59861** (CWE-94, no detection) — `src/Kiota.Builder/Writers/Ruby/CodeMethodWriter.cs:[93, 99, 127]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2026-59859** (CWE-94, no detection) — `src/Kiota.Builder/Writers/Php/CodeEnumWriter.cs:[51]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**

## go · command-injection — 2 missed

- **CVE-2026-52831** (CWE-78, no detection) — `pkg/platform/kube/functionres/lazy.go:[2150, 2169, 2188, 2212]`
  - note: curlCommand built with fmt.Sprintf from cron trigger headers and body
  - vygl fired 2 finding(s) from 2 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2024-2029** (CWE-78, no detection) — `backend/go/transcribe/transcript.go:[14, 15, 24]`
  - vygl fired 1 finding(s) from 1 rule(s) in this file; right-CWE rules present: **none**

## java · expression-injection — 2 missed

- **CVE-2025-56769** (CWE-917, no detection) — `hutool-extra/src/main/java/cn/hutool/extra/expression/engine/qlexpress/QLExpressEngine.java:[26, 34]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2024-12798** (CWE-917, no detection) — `logback-core/src/main/java/ch/qos/logback/core/boolex/JaninoEventEvaluatorBase.java:[57, 58, 70]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**

## javascript · open-redirect — 2 missed

- **CVE-2024-29041** (CWE-601, no detection) — `lib/response.js:[915]`
  - vygl fired 35 finding(s) from 14 rule(s) in this file; right-CWE rules present: open-redirect-audit
- **CVE-2025-62595** (CWE-601, no detection) — `lib/response.js:[326, 327]`
  - vygl fired 24 finding(s) from 6 rule(s) in this file; right-CWE rules present: open-redirect-audit

## javascript · hardcoded-secret — 2 missed

- **CVE-2026-49352** (CWE-798, no detection) — `src/lib/auth/dashboardSession.js:[3, 4]`
  - vygl fired 5 finding(s) from 4 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2025-69971** (CWE-798, no detection) — `server/api/jwt-helper.js:[6]`
  - vygl fired 15 finding(s) from 3 rule(s) in this file; right-CWE rules present: **none**

## other · xxe — 2 missed

- **CVE-2022-0272** (CWE-611, no detection) — `detekt-core/src/main/kotlin/io/gitlab/arturbosch/detekt/core/baseline/BaselineFormat.kt:[20, 22]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2024-55875** (CWE-611, no detection) — `core/format/xml/src/main/kotlin/org/http4k/format/Xml.kt:[42, 43, 44, 45, 46]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**

## other · path-traversal — 2 missed

- **CVE-2026-20613** (CWE-22, no detection) — `Sources/ContainerizationArchive/Reader.swift:[187, 190, 192]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2023-46122** (CWE-22, no detection) — `io/src/main/scala/sbt/io/IO.scala:[407, 414]`
  - vygl fired 1 finding(s) from 1 rule(s) in this file; right-CWE rules present: **none**

## php · path-traversal — 2 missed

- **CVE-2026-33354** (CWE-73, no detection) — `objects/aVideoEncoder.json.php:[190, 191, 193]`
  - vygl fired 165 finding(s) from 9 rule(s) in this file; right-CWE rules present: file-mutation-path-traversal, file-read-path-traversal, path-traversal, view-path-injection
- **CVE-2026-55474** (CWE-23, no detection) — `app/Http/Controllers/ActionlogController.php:[26, 31]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**

## php · ssrf — 2 missed

- **CVE-2026-33351** (CWE-918, SHAPE-MATCH) — `plugin/Live/standAloneFiles/saveDVR.json.php:[17, 27, 28]`
  - vygl fired 150 finding(s) from 19 rule(s) in this file; right-CWE rules present: http-client-ssrf, httpclient-ssrf, ssrf-curl, ssrf-stream
- **CVE-2024-25737** (CWE-918, no detection) — `module/VuFind/src/VuFind/Controller/CoverController.php:[128, 129, 131]`
  - vygl fired 1 finding(s) from 1 rule(s) in this file; right-CWE rules present: **none**

## php · command-injection — 2 missed

- **CVE-2024-35241** (CWE-77, no detection) — `src/Composer/Downloader/GitDownloader.php:[293, 294]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2025-52994** (CWE-78, no detection) — `phpthumb.gif.php:[117]`
  - vygl fired 1 finding(s) from 1 rule(s) in this file; right-CWE rules present: **none**

## python · unsafe-reflection — 2 missed

- **CVE-2024-1561** (CWE-470, no detection) — `gradio/routes.py:[702, 703]`
  - vygl fired 9 finding(s) from 4 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2024-49048** (CWE-470, no detection) — `torchgeo/models/api.py:[113]`
  - vygl fired 1 finding(s) from 1 rule(s) in this file; right-CWE rules present: **none**

## python · command-injection — 2 missed

- **CVE-2026-42563** (CWE-78, SHAPE-MATCH) — `dulwich/merge_drivers.py:[120, 124, 126]`
  - vygl fired 2 finding(s) from 2 rule(s) in this file; right-CWE rules present: subprocess-popen-shell-true, subprocess-shell-true
- **CVE-2025-67511** (CWE-78, no detection) — `src/cai/tools/command_and_control/sshpass.py:[44, 46, 47]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**

## ruby · code-injection — 2 missed

- **CVE-2026-53510** (CWE-94, no detection) — `lib/savon/model.rb:[31, 32, 40, 41]`
  - note: WSDL operation name interpolated into Ruby source
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2026-23885** (CWE-95, no detection) — `lib/alchemy/resources_helper.rb:[26]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**

## ruby · deserialization — 2 missed

- **CVE-2024-27281** (CWE-502, no detection) — `lib/rdoc/store.rb:[560, 619, 634, 654]`
  - note: .ri cache files loaded without a permitted-class filter
  - vygl fired 9 finding(s) from 1 rule(s) in this file; right-CWE rules present: **none**
- **CVE-2023-27531** (CWE-502, no detection) — `lib/kredis/type/json.rb:[11]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**

## cpp · command-injection — 1 missed

- **CVE-2026-41113** (CWE-78, no detection) — `qmail-remote.c:[412, 413]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**

## csharp · command-injection — 1 missed

- **CVE-2025-43858** (CWE-78, SHAPE-MATCH) — `YoutubeDLSharp/YoutubeDLProcess.cs:[103, 106, 108, 109]`
  - vygl fired 8 finding(s) from 2 rule(s) in this file; right-CWE rules present: command-injection-process-start, commandinjection

## go · ldap-injection — 1 missed

- **CVE-2026-53658** (CWE-90, no detection) — `lib/server/ldap/client.go:[175]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**

## go · ssrf — 1 missed

- **CVE-2026-33655** (CWE-918, SHAPE-MATCH) — `relay/mjproxy_handler.go:[52]`
  - vygl fired 9 finding(s) from 4 rule(s) in this file; right-CWE rules present: ssrf

## go · zip-slip — 1 missed

- **CVE-2026-88014** (CWE-22, no detection) — `backend/archive/zip/zip.go:[139]`
  - vygl fired 1 finding(s) from 1 rule(s) in this file; right-CWE rules present: ziparchive

## java · command-injection — 1 missed

- **CVE-2026-55673** (CWE-78, no detection) — `computation-local/src/main/java/com/powsybl/computation/local/UnixLocalCommandExecutor.java:[45, 53]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**

## java · ldap-injection — 1 missed

- **CVE-2022-2232** (CWE-90, no detection) — `federation/ldap/src/main/java/org/keycloak/storage/ldap/idm/store/ldap/LDAPOperationManager.java:[389]`
  - vygl fired 8 finding(s) from 3 rule(s) in this file; right-CWE rules present: ldapinjection

## java · hardcoded-secrets — 1 missed

- **CVE-2023-31581** (CWE-798, no detection) — `core/src/main/java/com/usthe/sureness/util/JsonWebTokenUtil.java:[21, 22, 41]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**

## java · weak-crypto — 1 missed

- **CVE-2024-29868** (CWE-338, no detection) — `streampipes-model/src/main/java/org/apache/streampipes/model/util/ElementIdGenerator.java:[46]`
  - vygl fired 2 finding(s) from 1 rule(s) in this file; right-CWE rules present: **none**

## javascript · nosql-injection — 1 missed

- **CVE-2026-29793** (CWE-943, no detection) — `packages/mongodb/src/adapter.ts:[89, 90]`
  - vygl fired 20 finding(s) from 4 rule(s) in this file; right-CWE rules present: mongoose-nosql-injection-audit, route-handler-nosql-injection-audit

## javascript · insecure-deserialization — 1 missed

- **CVE-2017-5954** (CWE-502, SHAPE-MATCH) — `lib/deserialize.js:[28]`
  - vygl fired 4 finding(s) from 3 rule(s) in this file; right-CWE rules present: mass-assignment-audit

## javascript · xxe — 1 missed

- **CVE-2024-34345** (CWE-611, no detection) — `src/validation/xmlValidator.node.ts:[52]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**

## javascript · insecure-randomness — 1 missed

- **CVE-2025-7783** (CWE-330, no detection) — `lib/form_data.js:[350]`
  - vygl fired 28 finding(s) from 14 rule(s) in this file; right-CWE rules present: **none**

## other · ssrf — 1 missed

- **GHSA-wfgq-w7cq-qj7j** (CWE-918, no detection) — `mistralrs-server-core/src/util.rs:[61, 70, 72, 106, 115, 116]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**

## other · command-injection — 1 missed

- **CVE-2026-32948** (CWE-78, no detection) — `main/src/main/scala/sbt/Resolvers.scala:[57, 89, 117, 138]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**

## other · sql-injection — 1 missed

- **CVE-2025-53549** (CWE-89, SHAPE-MATCH) — `crates/matrix-sdk-sqlite/src/event_cache_store.rs:[1161, 1173, 1183]`
  - vygl fired 8 finding(s) from 3 rule(s) in this file; right-CWE rules present: mysql-query-format-injection, postgres-client-format-injection, rusqlite-execute-format-injection

## other · deserialization — 1 missed

- **CVE-2025-53393** (CWE-502, no detection) — `akka-cluster-metrics/src/main/scala/akka/cluster/metrics/protobuf/MessageSerializer.scala:[256, 257, 258, 259]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**

## php · code-injection — 1 missed

- **CVE-2026-21450** (CWE-94, no detection) — `packages/Webkul/Admin/src/Http/Controllers/Reporting/Controller.php:[33, 48, 63]`
  - vygl fired 20 finding(s) from 4 rule(s) in this file; right-CWE rules present: **none**

## php · deserialization — 1 missed

- **CVE-2026-45077** (CWE-502, no detection) — `src/Symfony/Bridge/Monolog/Command/ServerLogCommand.php:[60, 109]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**

## php · hardcoded-secret — 1 missed

- **CVE-2023-5318** (CWE-798, no detection) — `userfiles/modules/twitter_feed/functions.php:[15, 19, 23, 28]`
  - vygl fired 1 finding(s) from 1 rule(s) in this file; right-CWE rules present: **none**

## php · file-inclusion — 1 missed

- **CVE-2025-22145** (CWE-98, no detection) — `src/Carbon/AbstractTranslator.php:[161]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**

## python · deserialization — 1 missed

- **CVE-2024-24590** (CWE-502, SHAPE-MATCH) — `clearml/binding/artifacts.py:[207]`
  - vygl fired 2 finding(s) from 2 rule(s) in this file; right-CWE rules present: pickle, pickle-loads-any

## python · code-injection — 1 missed

- **CVE-2024-34062** (CWE-94, SHAPE-MATCH) — `tqdm/cli.py:[35, 38]`
  - vygl fired 2 finding(s) from 1 rule(s) in this file; right-CWE rules present: eval

## python · ldap-injection — 1 missed

- **CVE-2026-24130** (CWE-90, no detection) — `moonraker/components/ldap.py:[78, 80, 83]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**

## ruby · sql-injection — 1 missed

- **CVE-2026-42087** (CWE-89, no detection) — `openc3/lib/openc3/models/cvt_model.rb:[274, 276, 294]`
  - vygl fired 0 finding(s) from 0 rule(s) in this file; right-CWE rules present: **none**
