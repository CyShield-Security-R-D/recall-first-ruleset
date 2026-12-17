# node-api — demonstration target

Known outcomes (authors' knowledge; not evaluation evidence):

| Handler | What it contains | Expected investigation |
|---|---|---|
| `GET /users` | query string concatenated into SQL | vulnerable |
| `GET /users/by-id` | `{text, values}` config object | reported; value is bound |
| `GET /reports/raw` | request name appended to a base path | vulnerable |
| `GET /reports/file` | `res.sendFile(name, {root})` | not reported by Vygl Focus (the `root` option confines the path); Vygl Sense flags it |
| `GET /preview` | client URL fetched as-is | vulnerable |
| `GET /preview/safe` | parsed-host allow-list, no redirects | reported; destination allow-listed |
