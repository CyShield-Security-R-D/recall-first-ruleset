# CVE miss worklist (scorer v2)

Every eligible CVE whose detection is not a discriminating one. `state` is detection/discrimination; unresolved cases need evidence work, not rule work.


## javascript · redos — 18

- **CVE-2024-21538** (CWE-1333) — not_detected/not_applicable: lib/util/escape.js: no right-family finding
- **CVE-2021-3765** (CWE-1333) — not_detected/not_applicable: src/lib/rtrim.js: no right-family finding
- **CVE-2021-3777** (CWE-1333) — not_detected/not_applicable: lib/tmpl.js: no right-family finding
- **CVE-2021-3803** (CWE-1333) — not_detected/not_applicable: src/parse.ts: no right-family finding
- **CVE-2021-35065** (CWE-1333) — not_detected/not_applicable: index.js: no right-family finding
- **CVE-2022-21680** (CWE-1333) — detected/unresolved: src/rules.js: right-family finding at the annotated lines
- **CVE-2022-25887** (CWE-1333) — not_detected/not_applicable: index.js: no right-family finding
- **CVE-2022-25927** (CWE-1333) — unresolved/not_applicable: src/ua-parser.js: vulnerable scan partial
- **CVE-2022-21670** (CWE-1333) — not_detected/not_applicable: lib/rules_inline/newline.js: no right-family finding
- **CVE-2023-25166** (CWE-1333) — unresolved/not_applicable: lib/index.js: vulnerable scan partial
- **CVE-2023-43646** (CWE-1333) — not_detected/not_applicable: index.js: no right-family finding
- **CVE-2023-4316** (CWE-1333) — unresolved/not_applicable: src/types.ts: vulnerable scan partial
- **CVE-2024-4067** (CWE-1333) — not_detected/not_applicable: index.js: no right-family finding
- **CVE-2025-5889** (CWE-1333) — not_detected/not_applicable: index.js: no right-family finding
- **CVE-2025-5891** (CWE-1333) — not_detected/not_applicable: lib/tools/Config.js: no right-family finding
- **CVE-2026-24001** (CWE-1333) — not_detected/not_applicable: src/patch/parse.ts: no right-family finding
- **CVE-2026-83606** (CWE-1333) — not_detected/not_applicable: lib/grammar.js: no right-family finding
- **CVE-2026-45617** (CWE-1333) — not_detected/not_applicable: src/filters/html.ts: no right-family finding

## javascript · prototype-pollution — 11

- **CVE-2023-26136** (CWE-1321) — not_detected/not_applicable: lib/memstore.js: no right-family finding
- **CVE-2026-85063** (CWE-1321) — not_detected/not_applicable: packages/csv-parse/lib/api/index.js: no right-family finding
- **CVE-2026-84368** (CWE-1321) — detected/unresolved: lib/messages.js: right-family finding at the annotated lines
- **CVE-2026-73088** (CWE-1321) — unresolved/not_applicable: node.js: vulnerable scan partial
- **CVE-2022-46175** (CWE-1321) — not_detected/not_applicable: lib/parse.js: no right-family finding
- **CVE-2023-0842** (CWE-1321) — unresolved/not_applicable: lib/parser.js: vulnerable scan partial
- **CVE-2021-23518** (CWE-1321) — not_detected/not_applicable: lib/index.js: no right-family finding
- **CVE-2021-26920** (CWE-1321) — not_detected/not_applicable: src/xmlparser/xmlNode.js: no right-family finding; src/xmlparser/OrderedObjParser.js: no right-family finding
- **CVE-2022-24999** (CWE-1321) — not_detected/not_applicable: lib/parse.js: no right-family finding
- **CVE-2025-57324** (CWE-1321) — not_detected/not_applicable: src/SingleInstanceStateController.ts: no right-family finding
- **CVE-2025-64718** (CWE-1321) — not_detected/not_applicable: lib/js-yaml/loader.js: no right-family finding

## javascript · xss — 10

- **CVE-2024-43796** (CWE-79) — not_detected/not_applicable: lib/response.js: no right-family finding
- **CVE-2024-43799** (CWE-79) — not_detected/not_applicable: index.js: no right-family finding
- **CVE-2024-43800** (CWE-79) — not_detected/not_applicable: index.js: no right-family finding
- **CVE-2024-11831** (CWE-79) — not_detected/not_applicable: index.js: no right-family finding
- **CVE-2026-61824** (CWE-79) — not_detected/not_applicable: src/extractors/substack.ts: no right-family finding; src/extractors/x-article.ts: no right-family finding
- **CVE-2026-68921** (CWE-79) — not_detected/not_applicable: packages/@dicebear/core/src/utils/svg.ts: no right-family finding; packages/@dicebear/initials/src/index.ts: no right-family finding
- **CVE-2026-55090** (CWE-79) — not_detected/not_applicable: src/node/utils/ExportHtml.ts: no right-family finding
- **CVE-2021-41184** (CWE-79) — unresolved/not_applicable: ui/position.js: vulnerable scan partial
- **CVE-2021-39199** (CWE-79) — not_detected/not_applicable: index.js: no right-family finding
- **CVE-2022-0437** (CWE-79) — not_detected/not_applicable: client/karma.js: no right-family finding

## python · path-traversal — 10

- **CVE-2026-9856** (CWE-22) — detected/persisted: src/transformers/processing_utils.py: no right-family finding; src/transformers/tokenization_utils_base.py: right-family finding at the annotated lines
- **CVE-2024-23334** (CWE-22) — not_detected/not_applicable: aiohttp/web_urldispatcher.py: no right-family finding
- **CVE-2023-51232** (CWE-22) — not_detected/not_applicable: python_modules/dagster/dagster/_core/storage/local_compute_log_manager.py: no right-family finding
- **CVE-2025-47273** (CWE-22) — not_detected/not_applicable: setuptools/package_index.py: no right-family finding
- **CVE-2024-27318** (CWE-22) — not_detected/not_applicable: onnx/external_data_helper.py: no right-family finding; onnx/model_container.py: no right-family finding
- **CVE-2026-27641** (CWE-22) — not_detected/not_applicable: src/flask_uploads/flask_uploads.py: no right-family finding
- **CVE-2021-40978** (CWE-22) — not_detected/not_applicable: mkdocs/livereload/__init__.py: no right-family finding
- **CVE-2021-43775** (CWE-22) — detected/persisted: aim/web/api/views.py: right-family finding at the annotated lines
- **CVE-2023-29159** (CWE-22) — not_detected/not_applicable: starlette/staticfiles.py: no right-family finding
- **CVE-2023-32309** (CWE-22) — not_detected/not_applicable: pymdownx/snippets.py: no right-family finding

## python · xss — 9

- **CVE-2024-21520** (CWE-79) — not_detected/not_applicable: rest_framework/templatetags/rest_framework.py: no right-family finding
- **CVE-2024-27306** (CWE-79) — not_detected/not_applicable: aiohttp/web_urldispatcher.py: no right-family finding
- **CVE-2023-27494** (CWE-79) — not_detected/not_applicable: lib/streamlit/components/v1/components.py: no right-family finding; lib/streamlit/server/routes.py: no right-family finding
- **CVE-2026-75526** (CWE-79) — not_detected/not_applicable: cms/plugin_rendering.py: no right-family finding
- **CVE-2026-59926** (CWE-79) — not_detected/not_applicable: src/mistune/directives/admonition.py: no right-family finding
- **CVE-2026-73262** (CWE-79) — not_detected/not_applicable: prowler/lib/outputs/html/html.py: no right-family finding
- **CVE-2026-34231** (CWE-79) — not_detected/not_applicable: slippers/templatetags/slippers.py: no right-family finding
- **CVE-2026-42150** (CWE-79) — not_detected/not_applicable: wlc/main.py: no right-family finding
- **CVE-2026-43979** (CWE-79) — not_detected/not_applicable: src/local_deep_research/web/services/pdf_service.py: no right-family finding

## go · path-traversal — 8

- **CVE-2026-52832** (CWE-22) — detected/persisted: pkg/processor/build/builder.go: right-family finding at the annotated lines
- **CVE-2026-59832** (CWE-22) — not_detected/not_applicable: kernel/server/serve.go: no right-family finding
- **CVE-2026-52813** (CWE-23) — not_detected/not_applicable: internal/repox/repox.go: no right-family finding
- **CVE-2026-64679** (CWE-22) — not_detected/not_applicable: server/events/working_dir.go: no right-family finding
- **CVE-2026-50553** (CWE-22) — not_detected/not_applicable: backend/cli/migrate.go: no right-family finding
- **CVE-2023-27475** (CWE-22) — detected/persisted: fsutil/operate.go: right-family finding at the annotated lines
- **CVE-2023-28105** (CWE-22) — detected/persisted: zip/unzip.go: right-family finding at the annotated lines
- **CVE-2025-53632** (CWE-22) — detected/unresolved: pkg/scenario/io.go: right-family finding at the annotated lines

## java · deserialization — 8

- **CVE-2026-33439** (CWE-502) — not_detected/not_applicable: jato-shaded/src/main/java/com/iplanet/jato/util/Encoder.java: no right-family finding
- **CVE-2026-40473** (CWE-502) — not_detected/not_applicable: components/camel-mina/src/main/java/org/apache/camel/component/mina/MinaConverter.java: no right-family finding
- **CVE-2026-41855** (CWE-502) — not_detected/not_applicable: spring-jms/src/main/java/org/springframework/jms/support/converter/MappingJackson2MessageConverter.java: no right-family finding
- **CVE-2026-33701** (CWE-502) — not_detected/not_applicable: instrumentation/rmi/javaagent/src/main/java/io/opentelemetry/javaagent/instrumentation/rmi/context/ContextPayload.java: no right-family finding
- **CVE-2023-42809** (CWE-502) — not_detected/not_applicable: redisson/src/main/java/org/redisson/codec/SerializationCodec.java: no right-family finding
- **CVE-2023-39010** (CWE-502) — not_detected/not_applicable: main/boofcv-io/src/main/java/boofcv/io/calibration/CalibrationIO.java: no right-family finding
- **CVE-2024-28213** (CWE-502) — not_detected/not_applicable: ngrinder-core/src/main/java/net/grinder/communication/Connector.java: no right-family finding
- **CVE-2026-44795** (CWE-502) — not_detected/not_applicable: kork/kork-secrets/src/main/java/com/netflix/spinnaker/kork/secrets/engines/AbstractStorageSecretEngine.java: no right-family finding

## javascript · path-traversal — 8

- **CVE-2024-12905** (CWE-22) — not_detected/not_applicable: index.js: no right-family finding
- **CVE-2025-48387** (CWE-22) — detected/unresolved: index.js: right-family finding at the annotated lines
- **CVE-2026-59149** (CWE-22) — not_detected/not_applicable: packages/commons-server/src/libs/server/server.ts: no right-family finding
- **CVE-2024-29180** (CWE-22) — not_detected/not_applicable: src/utils/getFilenameFromUrl.js: no right-family finding
- **CVE-2026-63667** (CWE-22) — not_detected/not_applicable: packages/import-export/lib/formats/gzip.js: no right-family finding
- **CVE-2026-54732** (CWE-22) — detected/unresolved: index.js: right-family finding at the annotated lines
- **CVE-2023-39584** (CWE-22) — not_detected/not_applicable: lib/plugins/tag/include_code.ts: no right-family finding
- **CVE-2025-67898** (CWE-36) — detected/unresolved: packages/mjml-parser-xml/src/index.js: right-family finding at the annotated lines

## javascript · code-injection — 8

- **CVE-2024-21534** (CWE-94) — detected/persisted: src/jsonpath-node.js: no right-family finding; src/jsonpath.js: right-family finding at the annotated lines
- **CVE-2024-21511** (CWE-94) — not_detected/not_applicable: lib/parsers/text_parser.js: no right-family finding; lib/parsers/binary_parser.js: no right-family finding
- **CVE-2024-4367** (CWE-94) — unresolved/not_applicable: src/display/font_loader.js: no right-family finding; src/core/evaluator.js: vulnerable scan partial
- **CVE-2022-29078** (CWE-94) — not_detected/not_applicable: lib/ejs.js: no right-family finding
- **CVE-2021-23337** (CWE-94) — unresolved/not_applicable: lodash.js: vulnerable scan partial
- **CVE-2021-21353** (CWE-94) — unresolved/not_applicable: packages/pug-code-gen/index.js: vulnerable scan partial
- **CVE-2024-54152** (CWE-94) — unresolved/not_applicable: lib/parse.js: vulnerable scan partial
- **CVE-2024-51757** (CWE-94) — not_detected/not_applicable: packages/happy-dom/src/fetch/utilities/SyncFetchScriptBuilder.ts: no right-family finding

## php · sql-injection — 8

- **CVE-2026-33770** (CWE-89) — not_detected/not_applicable: objects/category.php: no right-family finding
- **CVE-2022-0153** (CWE-89) — not_detected/not_applicable: src/Backend/Modules/FormBuilder/Engine/Model.php: no right-family finding
- **CVE-2022-0224** (CWE-89) — not_detected/not_applicable: htdocs/compta/sociales/list.php: no right-family finding
- **CVE-2023-1545** (CWE-89) — not_detected/not_applicable: api/Model/AuthModel.php: no right-family finding
- **CVE-2023-2338** (CWE-89) — not_detected/not_applicable: bundles/AdminBundle/Controller/Admin/Asset/AssetController.php: no right-family finding
- **CVE-2024-27299** (CWE-89) — unresolved/not_applicable: phpmyfaq/src/phpMyFAQ/News.php: vulnerable scan partial
- **CVE-2025-54119** (CWE-89) — not_detected/not_applicable: drivers/adodb-sqlite3.inc.php: no right-family finding
- **CVE-2025-46337** (CWE-89) — not_detected/not_applicable: drivers/adodb-postgres64.inc.php: no right-family finding

## java · xxe — 7

- **CVE-2026-54079** (CWE-611) — not_detected/not_applicable: validation-model/src/main/java/org/verapdf/gf/model/impl/pd/GFPDAcroForm.java: no right-family finding; validation-model/src/main/java/org/verapdf/gf/model/tools/DictionaryKeysHelper.java: no right-fa
- **CVE-2026-54640** (CWE-611) — not_detected/not_applicable: agent/src/main/java/org/openremote/agent/protocol/knx/KNXProtocol.java: no right-family finding
- **CVE-2026-40998** (CWE-611) — not_detected/not_applicable: spring-xml/src/main/java/org/springframework/xml/xpath/Jaxp13XPathTemplate.java: no right-family finding
- **CVE-2025-65482** (CWE-611) — not_detected/not_applicable: document/fr.opensagres.xdocreport.document/src/main/java/fr/opensagres/xdocreport/document/preprocessor/sax/SAXXDocPreprocessor.java: no right-family finding
- **CVE-2021-23792** (CWE-611) — not_detected/not_applicable: imageio/imageio-metadata/src/main/java/com/twelvemonkeys/imageio/metadata/xmp/XMPReader.java: no right-family finding
- **CVE-2022-0219** (CWE-611) — not_detected/not_applicable: jadx-core/src/main/java/jadx/core/export/ExportGradleProject.java: no right-family finding
- **CVE-2025-27136** (CWE-611) — not_detected/not_applicable: local-s3-rest/src/main/java/com/robothy/s3/rest/LocalS3.java: no right-family finding; local-s3-rest/src/main/java/com/robothy/s3/rest/utils/XmlUtils.java: no right-family finding

## python · sql-injection — 7

- **CVE-2026-55509** (CWE-89) — detected/unresolved: wsgidav/samples/mysql_dav_provider.py: right-family finding at the annotated lines
- **CVE-2025-55156** (CWE-89) — detected/persisted: src/pyload/core/database/file_database.py: right-family finding at the annotated lines
- **CVE-2024-5225** (CWE-89) — unresolved/not_applicable: litellm/proxy/proxy_server.py: vulnerable scan partial
- **CVE-2022-41892** (CWE-89) — not_detected/not_applicable: arches/app/models/concept.py: no right-family finding
- **CVE-2025-24793** (CWE-89) — not_detected/not_applicable: src/snowflake/connector/pandas_tools.py: no right-family finding
- **CVE-2026-21892** (CWE-89) — not_detected/not_applicable: parsl/monitoring/visualization/views.py: no right-family finding
- **CVE-2026-33545** (CWE-89) — detected/persisted: mobsf/MobSF/utils.py: right-family finding at the annotated lines

## csharp · path-traversal — 6

- **CVE-2026-48798** (CWE-22) — not_detected/not_applicable: src/Renci.SshNet/ScpClient.cs: no right-family finding
- **CVE-2026-53598** (CWE-22) — detected/persisted: runtime/csharp/Prompty.Core/ReferenceResolver.cs: right-family finding at the annotated lines
- **CVE-2024-28698** (CWE-22) — not_detected/not_applicable: Source/Csla/Reflection/MethodCaller.cs: no right-family finding
- **CVE-2023-30626** (CWE-22) — detected/persisted: MediaBrowser.Controller/ClientEvent/ClientEventLogger.cs: right-family finding at the annotated lines
- **CVE-2021-23407** (CWE-22) — detected/persisted: elFinder.Net.Core/elFinder.Net.Drivers.FileSystem/Helpers/PathHelper.cs: no right-family finding; elFinder.Net.Core/elFinder.Net.Drivers.FileSystem/Extensions/IDirectoryExtensions.cs: right-family fin
- **GHSA-6q65-j4jw-9cg8** (CWE-22) — not_detected/not_applicable: src/Framework/Framework/ResourceManagement/LocalResourceUrlManager.cs: no right-family finding

## cpp · buffer-overflow — 5

- **CVE-2025-64031** (CWE-122) — detected/persisted: libarchive/archive_write_add_filter_gzip.c: right-family finding at the annotated lines
- **CVE-2026-27821** (CWE-787) — detected/unresolved: src/filters/dmx_nhml.c: right-family finding at the annotated lines
- **CVE-2026-71979** (CWE-121) — detected/unresolved: libs/indicore/lilxml.cpp: right-family finding at the annotated lines
- **CVE-2024-22667** (CWE-121) — detected/unresolved: src/map.c: right-family finding at the annotated lines
- **CVE-2024-28219** (CWE-787) — detected/unresolved: src/_imagingcms.c: right-family finding at the annotated lines

## go · sql-injection — 5

- **CVE-2026-72811** (CWE-89) — not_detected/not_applicable: kernel/model/backlink.go: no right-family finding
- **CVE-2026-8462** (CWE-89) — not_detected/not_applicable: openmeter/streaming/clickhouse/utils_query.go: no right-family finding
- **CVE-2023-30625** (CWE-89) — detected/persisted: router/failed-events-manager.go: right-family finding at the annotated lines
- **CVE-2025-48949** (CWE-89) — not_detected/not_applicable: persistence/artist_repository.go: no right-family finding
- **CVE-2025-54379** (CWE-89) — detected/unresolved: internal/pkg/store/sql/sqlTs.go: right-family finding at the annotated lines

## java · path-traversal — 5

- **CVE-2026-55552** (CWE-22) — not_detected/not_applicable: yamcs-core/src/main/java/org/yamcs/http/StaticFileHandler.java: no right-family finding
- **CVE-2026-43975** (CWE-22) — detected/persisted: wicket-core/src/main/java/org/apache/wicket/markup/html/form/upload/resource/FolderUploadsFileManager.java: right-family finding at the annotated lines
- **CVE-2025-48977** (CWE-23) — not_detected/not_applicable: modules/core/src/main/java/org/apache/ignite/internal/processors/rest/handlers/log/GridLogCommandHandler.java: no right-family finding
- **CVE-2024-42499** (CWE-22) — not_detected/not_applicable: src/fitnesse/responders/testHistory/HistoryComparerResponder.java: no right-family finding
- **CVE-2024-25125** (CWE-22) — detected/persisted: digdag-core/src/main/java/io/digdag/core/log/LocalFileLogServerFactory.java: right-family finding at the annotated lines

## python · xxe — 5

- **CVE-2025-6984** (CWE-611) — detected/persisted: libs/community/langchain_community/document_loaders/evernote.py: right-family finding at the annotated lines
- **CVE-2023-45139** (CWE-611) — detected/persisted: Lib/fontTools/subset/svg.py: right-family finding at the annotated lines
- **CVE-2025-46726** (CWE-611) — detected/persisted: langroid/agent/xml_tool_message.py: right-family finding at the annotated lines
- **CVE-2023-26043** (CWE-611) — detected/unresolved: geonode/geoserver/helpers.py: right-family finding at the annotated lines; geonode/geoserver/views.py: right-family finding at the annotated lines
- **CVE-2024-6961** (CWE-611) — detected/persisted: guardrails/schema/rail_schema.py: right-family finding at the annotated lines; guardrails/classes/templating/constants_container.py: right-family finding at the annotated lines

## java · sql-injection — 4

- **CVE-2026-76904** (CWE-89) — not_detected/not_applicable: modules/plugin/jdbc/jdbc-postgis/src/main/java/org/geotools/data/postgis/FilterToSqlHelper.java: no right-family finding
- **GHSA-cgfv-jrfp-2r7v** (CWE-89) — not_detected/not_applicable: manager/src/main/java/org/openremote/manager/datapoint/AssetDatapointService.java: no right-family finding
- **CVE-2025-62728** (CWE-89) — not_detected/not_applicable: standalone-metastore/metastore-server/src/main/java/org/apache/hadoop/hive/metastore/MetaStoreDirectSql.java: no right-family finding
- **CVE-2022-31197** (CWE-89) — not_detected/not_applicable: pgjdbc/src/main/java/org/postgresql/jdbc/PgResultSet.java: no right-family finding

## java · unsafe-reflection — 4

- **CVE-2026-63337** (CWE-470) — not_detected/not_applicable: src/main/java/com/rabbitmq/tools/jsonrpc/ProcedureDescription.java: no right-family finding
- **CVE-2026-62379** (CWE-470) — not_detected/not_applicable: openam-core/src/main/java/com/sun/identity/authentication/share/AuthXMLUtils.java: no right-family finding
- **CVE-2026-46718** (CWE-470) — detected/unresolved: core/src/main/java/org/apache/calcite/model/ModelHandler.java: right-family finding at the annotated lines
- **CVE-2026-25526** (CWE-470) — not_detected/not_applicable: src/main/java/com/hubspot/jinjava/lib/tag/ForTag.java: no right-family finding

## javascript · command-injection — 4

- **CVE-2024-56334** (CWE-78) — detected/persisted: lib/network.js: right-family finding at the annotated lines
- **CVE-2026-41501** (CWE-77) — detected/unresolved: npm/install.js: right-family finding at the annotated lines
- **CVE-2022-29256** (CWE-78) — not_detected/not_applicable: lib/libvips.js: no right-family finding
- **CVE-2025-64756** (CWE-78) — not_detected/not_applicable: src/bin.mts: no right-family finding

## javascript · sql-injection — 4

- **CVE-2026-54658** (CWE-89) — not_detected/not_applicable: packages/clickhouse/src/core/utils.ts: no right-family finding
- **CVE-2026-47720** (CWE-89) — detected/unresolved: server/runtime/storage/tdengine/index.js: right-family finding at the annotated lines
- **CVE-2018-25066** (CWE-89) — not_detected/not_applicable: src/lib/sqlBuilder.js: no right-family finding
- **CVE-2025-29189** (CWE-89) — detected/persisted: packages/components/nodes/recordmanager/PostgresRecordManager/PostgresRecordManager.ts: right-family finding at the annotated lines

## python · template-injection — 4

- **CVE-2026-37004** (CWE-1336) — not_detected/not_applicable: litellm/integrations/dotprompt/prompt_manager.py: no right-family finding
- **CVE-2026-46439** (CWE-1336) — not_detected/not_applicable: trestle/core/commands/author/jinja.py: no right-family finding
- **CVE-2021-4315** (CWE-1336) — detected/unresolved: psiturk/experiment.py: right-family finding at the annotated lines
- **CVE-2024-41950** (CWE-1336) — detected/persisted: haystack/components/builders/chat_prompt_builder.py: right-family finding at the annotated lines; haystack/components/builders/prompt_builder.py: no right-family finding

## python · ssrf — 4

- **CVE-2026-35187** (CWE-918) — not_detected/not_applicable: src/pyload/core/api/__init__.py: no right-family finding
- **CVE-2024-1183** (CWE-918) — detected/persisted: gradio/routes.py: right-family finding at the annotated lines
- **CVE-2026-32871** (CWE-918) — not_detected/not_applicable: src/fastmcp/utilities/openapi/director.py: no right-family finding
- **CVE-2026-42352** (CWE-918) — detected/persisted: pygeoapi/process/manager/base.py: right-family finding at the annotated lines

## ruby · command-injection — 4

- **CVE-2026-0980** (CWE-78) — not_detected/not_applicable: lib/rubyipmi.rb: no right-family finding; lib/rubyipmi/ipmitool/commands/basecommand.rb: no right-family finding
- **CVE-2025-53623** (CWE-78) — not_detected/not_applicable: lib/job-iteration/csv_enumerator.rb: no right-family finding
- **CVE-2023-28102** (CWE-78) — not_detected/not_applicable: lib/discordrb/voice/encoder.rb: no right-family finding
- **CVE-2024-42360** (CWE-77) — not_detected/not_applicable: lib/sequenceserver/database.rb: no right-family finding

## cpp · format-string — 3

- **CVE-2026-68553** (CWE-134) — detected/persisted: src/apps/relay/hiredis_libevent2.c: right-family finding at the annotated lines
- **CVE-2022-4639** (CWE-134) — not_detected/not_applicable: probe.c: no right-family finding
- **CVE-2023-48221** (CWE-134) — not_detected/not_applicable: src/sdp/bundle.c: no right-family finding

## csharp · zip-slip — 3

- **CVE-2026-44788** (CWE-22) — detected/persisted: src/SharpCompress/Archives/IArchiveExtensions.cs: right-family finding at the annotated lines; src/SharpCompress/Archives/IAsyncArchiveExtensions.cs: right-family finding at the annotated lines
- **CVE-2024-48510** (CWE-22) — unresolved/not_applicable: src/Zip/ZipEntry.Extract.cs: vulnerable scan partial
- **CVE-2021-23415** (CWE-22) — not_detected/not_applicable: elFinder.AspNet/Drivers/FileSystem/FileSystemDriver.cs: no right-family finding

## csharp · weak-crypto — 3

- **CVE-2026-50268** (CWE-327) — not_detected/not_applicable: src/Configuration/src/Encryption/Cryptography/RsaKeyStoreDecryptor.cs: no right-family finding
- **CVE-2021-4248** (CWE-330) — not_detected/not_applicable: DNS/Protocol/Request.cs: no right-family finding
- **CVE-2025-49015** (CWE-297) — not_detected/not_applicable: src/Couchbase/Core/IO/Authentication/X509/CertificateFactory.cs: no right-family finding

## java · ssrf — 3

- **CVE-2026-22742** (CWE-918) — not_detected/not_applicable: models/spring-ai-bedrock-converse/src/main/java/org/springframework/ai/bedrock/converse/BedrockProxyChatModel.java: no right-family finding
- **GHSA-68r5-9hpg-7qw9** (CWE-918) — not_detected/not_applicable: opendj-dsml-servlet/src/main/java/org/opends/dsml/protocol/ByteStringUtility.java: no right-family finding
- **CVE-2022-41401** (CWE-918) — not_detected/not_applicable: main/src/com/google/refine/importing/ImportingUtilities.java: no right-family finding

## javascript · ssrf — 3

- **CVE-2024-34351** (CWE-918) — not_detected/not_applicable: packages/next/src/server/app-render/action-handler.ts: no right-family finding
- **CVE-2022-35949** (CWE-918) — not_detected/not_applicable: index.js: no right-family finding; lib/core/util.js: no right-family finding
- **CVE-2024-39338** (CWE-918) — not_detected/not_applicable: lib/adapters/http.js: no right-family finding; lib/helpers/isAbsoluteURL.js: no right-family finding

## php · xss — 3

- **CVE-2026-52881** (CWE-79) — not_detected/not_applicable: admin/install.php: no right-family finding
- **CVE-2026-62944** (CWE-79) — not_detected/not_applicable: print_all_bug_page_word.php: no right-family finding
- **CVE-2025-64049** (CWE-79) — not_detected/not_applicable: redaxo/src/addons/mediapool/pages/media.list.php: no right-family finding

## php · xxe — 3

- **CVE-2025-47778** (CWE-611) — not_detected/not_applicable: src/Sulu/Bundle/MediaBundle/FileInspector/SvgFileInspector.php: no right-family finding
- **CVE-2023-38490** (CWE-611) — not_detected/not_applicable: src/Toolkit/Xml.php: no right-family finding
- **CVE-2025-48882** (CWE-611) — not_detected/not_applicable: src/Math/Reader/MathML.php: no right-family finding

## python · hardcoded-secret — 3

- **CVE-2026-57147** (CWE-798) — not_detected/not_applicable: src/praisonai-platform/praisonai_platform/services/auth_service.py: no right-family finding
- **CVE-2021-40494** (CWE-798) — not_detected/not_applicable: app/__metadata__.py: no right-family finding
- **CVE-2024-3408** (CWE-798) — not_detected/not_applicable: dtale/app.py: no right-family finding

## csharp · sql-injection — 2

- **CVE-2026-45288** (CWE-89) — not_detected/not_applicable: src/Marten/Linq/SqlGeneration/Filters/FullTextWhereFragment.cs: no right-family finding
- **CVE-2024-39677** (CWE-89) — not_detected/not_applicable: src/NHibernate/Type/AbstractStringType.cs: no right-family finding; src/NHibernate/Type/AbstractCharType.cs: no right-family finding

## csharp · xss — 2

- **CVE-2025-48377** (CWE-79) — not_detected/not_applicable: DNN Platform/Library/ExtensionPoints/ToolBarButtonRenderer.cs: no right-family finding
- **CVE-2022-0159** (CWE-79) — not_detected/not_applicable: src/OrchardCore.Modules/OrchardCore.Contents/Views/Admin/Create.cshtml: unsupported: no rules; src/OrchardCore.Modules/OrchardCore.Contents/Views/Admin/Edit.cshtml: unsupported: no rules; src/OrchardC

## csharp · deserialization — 2

- **CVE-2021-23758** (CWE-502) — unresolved/not_applicable: AjaxPro/JSON/JavaScriptDeserializer.cs: vulnerable scan partial
- **CVE-2022-23535** (CWE-502) — not_detected/not_applicable: LiteDB/Client/Mapper/BsonMapper.Deserialize.cs: no right-family finding

## csharp · code-injection — 2

- **CVE-2026-59861** (CWE-94) — unresolved/not_applicable: src/Kiota.Builder/Writers/Ruby/CodeMethodWriter.cs: vulnerable scan partial
- **CVE-2026-59859** (CWE-94) — not_detected/not_applicable: src/Kiota.Builder/Writers/Php/CodeEnumWriter.cs: no right-family finding

## go · command-injection — 2

- **CVE-2026-52831** (CWE-78) — not_detected/not_applicable: pkg/platform/kube/functionres/lazy.go: no right-family finding
- **CVE-2024-2029** (CWE-78) — not_detected/not_applicable: backend/go/transcribe/transcript.go: no right-family finding

## java · expression-injection — 2

- **CVE-2025-56769** (CWE-917) — not_detected/not_applicable: hutool-extra/src/main/java/cn/hutool/extra/expression/engine/qlexpress/QLExpressEngine.java: no right-family finding
- **CVE-2024-12798** (CWE-917) — not_detected/not_applicable: logback-core/src/main/java/ch/qos/logback/core/boolex/JaninoEventEvaluatorBase.java: no right-family finding

## javascript · open-redirect — 2

- **CVE-2024-29041** (CWE-601) — not_detected/not_applicable: lib/response.js: no right-family finding
- **CVE-2025-62595** (CWE-601) — not_detected/not_applicable: lib/response.js: no right-family finding

## javascript · hardcoded-secret — 2

- **CVE-2026-49352** (CWE-798) — not_detected/not_applicable: src/lib/auth/dashboardSession.js: no right-family finding
- **CVE-2025-69971** (CWE-798) — not_detected/not_applicable: server/api/jwt-helper.js: no right-family finding

## other · xxe — 2

- **CVE-2022-0272** (CWE-611) — not_detected/not_applicable: detekt-core/src/main/kotlin/io/gitlab/arturbosch/detekt/core/baseline/BaselineFormat.kt: no right-family finding
- **CVE-2024-55875** (CWE-611) — not_detected/not_applicable: core/format/xml/src/main/kotlin/org/http4k/format/Xml.kt: no right-family finding

## other · path-traversal — 2

- **CVE-2026-20613** (CWE-22) — not_detected/not_applicable: Sources/ContainerizationArchive/Reader.swift: no right-family finding
- **CVE-2023-46122** (CWE-22) — not_detected/not_applicable: io/src/main/scala/sbt/io/IO.scala: no right-family finding

## php · path-traversal — 2

- **CVE-2026-33354** (CWE-73) — not_detected/not_applicable: objects/aVideoEncoder.json.php: no right-family finding
- **CVE-2026-55474** (CWE-23) — not_detected/not_applicable: app/Http/Controllers/ActionlogController.php: no right-family finding

## php · ssrf — 2

- **CVE-2026-33351** (CWE-918) — detected/persisted: plugin/Live/standAloneFiles/saveDVR.json.php: right-family finding at the annotated lines
- **CVE-2024-25737** (CWE-918) — not_detected/not_applicable: module/VuFind/src/VuFind/Controller/CoverController.php: no right-family finding

## php · command-injection — 2

- **CVE-2024-35241** (CWE-77) — not_detected/not_applicable: src/Composer/Downloader/GitDownloader.php: no right-family finding
- **CVE-2025-52994** (CWE-78) — not_detected/not_applicable: phpthumb.gif.php: no right-family finding

## python · deserialization — 2

- **CVE-2024-24590** (CWE-502) — detected/persisted: clearml/binding/artifacts.py: right-family finding at the annotated lines
- **CVE-2024-9701** (CWE-502) — detected/site_removed: kedro/framework/session/shelvestore.py: right-family finding at the annotated lines

## python · unsafe-reflection — 2

- **CVE-2024-1561** (CWE-470) — not_detected/not_applicable: gradio/routes.py: no right-family finding
- **CVE-2024-49048** (CWE-470) — not_detected/not_applicable: torchgeo/models/api.py: no right-family finding

## python · command-injection — 2

- **CVE-2026-42563** (CWE-78) — detected/persisted: dulwich/merge_drivers.py: right-family finding at the annotated lines
- **CVE-2025-67511** (CWE-78) — not_detected/not_applicable: src/cai/tools/command_and_control/sshpass.py: no right-family finding

## ruby · code-injection — 2

- **CVE-2026-53510** (CWE-94) — not_detected/not_applicable: lib/savon/model.rb: no right-family finding
- **CVE-2026-23885** (CWE-95) — not_detected/not_applicable: lib/alchemy/resources_helper.rb: no right-family finding

## ruby · deserialization — 2

- **CVE-2024-27281** (CWE-502) — not_detected/not_applicable: lib/rdoc/store.rb: no right-family finding
- **CVE-2023-27531** (CWE-502) — not_detected/not_applicable: lib/kredis/type/json.rb: no right-family finding

## cpp · command-injection — 1

- **CVE-2026-41113** (CWE-78) — unresolved/not_applicable: qmail-remote.c: vulnerable scan failed

## csharp · command-injection — 1

- **CVE-2025-43858** (CWE-78) — detected/persisted: YoutubeDLSharp/YoutubeDLProcess.cs: right-family finding at the annotated lines

## go · ldap-injection — 1

- **CVE-2026-53658** (CWE-90) — not_detected/not_applicable: lib/server/ldap/client.go: no right-family finding

## go · ssrf — 1

- **CVE-2026-33655** (CWE-918) — detected/persisted: relay/mjproxy_handler.go: right-family finding at the annotated lines; controller/video_proxy.go: no right-family finding

## go · zip-slip — 1

- **CVE-2026-88014** (CWE-22) — not_detected/not_applicable: backend/archive/zip/zip.go: no right-family finding

## java · command-injection — 1

- **CVE-2026-55673** (CWE-78) — not_detected/not_applicable: computation-local/src/main/java/com/powsybl/computation/local/UnixLocalCommandExecutor.java: no right-family finding; computation-local/src/main/java/com/powsybl/computation/local/WindowsLocalCommandE

## java · ldap-injection — 1

- **CVE-2022-2232** (CWE-90) — not_detected/not_applicable: federation/ldap/src/main/java/org/keycloak/storage/ldap/idm/store/ldap/LDAPOperationManager.java: no right-family finding

## java · hardcoded-secrets — 1

- **CVE-2023-31581** (CWE-798) — not_detected/not_applicable: core/src/main/java/com/usthe/sureness/util/JsonWebTokenUtil.java: no right-family finding

## java · weak-crypto — 1

- **CVE-2024-29868** (CWE-338) — not_detected/not_applicable: streampipes-model/src/main/java/org/apache/streampipes/model/util/ElementIdGenerator.java: no right-family finding

## javascript · nosql-injection — 1

- **CVE-2026-29793** (CWE-943) — not_detected/not_applicable: packages/mongodb/src/adapter.ts: no right-family finding

## javascript · insecure-deserialization — 1

- **CVE-2017-5954** (CWE-502) — detected/persisted: lib/deserialize.js: right-family finding at the annotated lines

## javascript · xxe — 1

- **CVE-2024-34345** (CWE-611) — not_detected/not_applicable: src/validation/xmlValidator.node.ts: no right-family finding

## javascript · insecure-randomness — 1

- **CVE-2025-7783** (CWE-330) — not_detected/not_applicable: lib/form_data.js: no right-family finding

## other · ssrf — 1

- **GHSA-wfgq-w7cq-qj7j** (CWE-918) — not_detected/not_applicable: mistralrs-server-core/src/util.rs: no right-family finding

## other · command-injection — 1

- **CVE-2026-32948** (CWE-78) — not_detected/not_applicable: main/src/main/scala/sbt/Resolvers.scala: no right-family finding

## other · deserialization — 1

- **CVE-2025-53393** (CWE-502) — not_detected/not_applicable: akka-cluster-metrics/src/main/scala/akka/cluster/metrics/protobuf/MessageSerializer.scala: no right-family finding

## php · code-injection — 1

- **CVE-2026-21450** (CWE-94) — not_detected/not_applicable: packages/Webkul/Admin/src/Http/Controllers/Reporting/Controller.php: no right-family finding

## php · deserialization — 1

- **CVE-2026-45077** (CWE-502) — not_detected/not_applicable: src/Symfony/Bridge/Monolog/Command/ServerLogCommand.php: no right-family finding

## php · hardcoded-secret — 1

- **CVE-2023-5318** (CWE-798) — not_detected/not_applicable: userfiles/modules/twitter_feed/functions.php: no right-family finding

## php · file-inclusion — 1

- **CVE-2025-22145** (CWE-98) — not_detected/not_applicable: src/Carbon/AbstractTranslator.php: no right-family finding

## python · ldap-injection — 1

- **CVE-2026-24130** (CWE-90) — not_detected/not_applicable: moonraker/components/ldap.py: no right-family finding

## ruby · sql-injection — 1

- **CVE-2026-42087** (CWE-89) — not_detected/not_applicable: openc3/lib/openc3/models/cvt_model.rb: no right-family finding
