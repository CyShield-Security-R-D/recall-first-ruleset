# flask-shop — demonstration target

A deliberately small Flask service used by docs/USAGE.md to demonstrate the three
usage modes. It is **not** a benchmark case and its outcomes are known to the
authors; do not report results on it as evaluation evidence.

| Route / function | What it contains | Expected investigation |
|---|---|---|
| `search_products` | request value in an f-string query | vulnerable |
| `recent_orders` | `ORDER BY` column from a constant mapping | not reported: the lookup stops taint |
| `report` | `int()`-coerced id | flagged; safe (numeric coercion) |
| `audit_entry` | `text()` statement with bound parameters | not reported by Vygl Focus (bound parameters); Vygl Sense flags it |
| `customer_notes` | comment claims middleware sanitises; it does not | vulnerable despite the comment |
| `legacy_lookup` | quote-doubling "escape" | vulnerable (manual escaping is insufficient) |
| `lookup` | registered with `add_url_rule`, no decorator | reachable; needs route-registration context |
| `export_rows` | reads `request` but is never routed or called here | unresolved: reachability unknown |
| `download_invoice` | `send_file(os.path.join(base, name))` | vulnerable (path traversal) |
| `view_invoice` | `send_from_directory` | not reported (safe serving API) |
| `repository.find_customer` | SQL built in another module | not reported: cross-file flow (rule limitation) |
