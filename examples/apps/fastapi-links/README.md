# fastapi-links — demonstration target

Known outcomes (authors' knowledge; not evaluation evidence):

| Route | What it contains | Expected investigation |
|---|---|---|
| `preview` | client URL fetched as-is | vulnerable |
| `audit` | URL from a `Depends()` settings object | reported; not attacker-controlled |
| `partner_user` | encoded path segment on a constant origin | reported; destination fixed |
