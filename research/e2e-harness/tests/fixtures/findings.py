"""Fixture finding dicts exercising every branch of Vigil's _build_user_prompt.

Shapes match what the scan layer produces (SAST) plus SCA/secrets/container to
cover the conditional blocks (date preamble, KEV/EPSS, version-mismatch, secrets
file-context, container metadata, dataflow trace, enhanced context)."""

FINDINGS = [
    # 1. SAST with taint dataflow (the benchmark's primary shape)
    {
        "rule_id_external": "vygl.java.inject.sql-injection-getparameter",
        "title": "SQL injection from request parameter",
        "scan_type": "sast",
        "severity": "high",
        "confidence": "medium",
        "file_path": "src/main/java/org/owasp/benchmark/testcode/BenchmarkTest00001.java",
        "start_line": 54,
        "end_line": 54,
        "cwes": [89],
        "description": "Untrusted request data reaches a JDBC executeQuery sink.",
        "snippet": "String q = request.getParameter(\"q\");\nstmt.executeQuery(\"SELECT * FROM users WHERE name='\" + q + \"'\");",
        "dataflow_trace": {
            "source": [{"path": "BenchmarkTest00001.java", "start_line": 52, "tracked": "request.getParameter(\"q\")", "content": "String q = request.getParameter(\"q\");"}],
            "intermediate_vars": [{"path": "BenchmarkTest00001.java", "start_line": 53, "tracked": "q", "content": "String sql = \"...\" + q;"}],
            "sink": [{"path": "BenchmarkTest00001.java", "start_line": 54, "tracked": "sql", "content": "stmt.executeQuery(sql);"}],
        },
    },
    # 2. SAST, minimal (no dataflow, no confidence)
    {
        "rule_id_external": "vygl.java.crypto.weak-hash-md5",
        "title": "Weak hash (MD5)",
        "scan_type": "sast",
        "severity": "medium",
        "file_path": "BenchmarkTest00003.java",
        "start_line": 40,
        "end_line": 42,
        "cwes": [328, 327],
        "snippet": "MessageDigest.getInstance(\"MD5\");",
    },
    # 3. SCA with KEV + EPSS + version mismatch (date preamble, threat-intel)
    {
        "rule_id_external": "GHSA-xxxx",
        "title": "Deserialization RCE in acme-lib",
        "scan_type": "sca",
        "severity": "critical",
        "cwes": [502],
        "cve_ids": ["CVE-2025-99999"],
        "package_name": "acme-lib",
        "package_version": "4.0.1",
        "fixed_versions": ["2.6.1"],
        "epss_score": 0.732,
        "epss_percentile": 0.98,
        "kev": True,
        "kev_added_date": "2026-01-15",
        "kev_known_ransomware": True,
        "description": "Unsafe deserialization allows RCE.",
    },
    # 4. Secrets, test-fixture path (file-context branch)
    {
        "rule_id_external": "generic-api-key",
        "title": "Hardcoded API key",
        "scan_type": "secrets",
        "severity": "high",
        "file_path": "src/test/resources/fixtures/config.yaml",
        "start_line": 3,
        "snippet": "api_key: sk-test-abc123",
    },
    # 5. Container (image metadata block)
    {
        "rule_id_external": "CVE-2024-1234",
        "title": "OpenSSL CVE in base image",
        "scan_type": "container",
        "severity": "high",
        "cwes": [125],
        "cve_ids": ["CVE-2024-1234"],
        "package_name": "openssl",
        "package_version": "3.0.2",
        "fixed_versions": ["3.0.13"],
        "metadata": {
            "image_ref": "acme/app:1.2.3",
            "pkg_type": "deb",
            "is_os_package": True,
            "layer_index": 0,
            "ecosystem": "Debian",
            "urgency": "unimportant",
            "advisory_url": "https://security-tracker.debian.org/tracker/CVE-2024-1234",
        },
    },
]
