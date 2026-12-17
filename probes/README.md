# Positive-control probes

`semgrep --test` fixtures prove two things: the rule fires on the bug, and it stays quiet on a
near-miss of the same shape. They cannot prove the third thing that matters when a rule is
*narrowed* — that it still fires on the other shapes of the same bug.

Every probe here was written to reproduce a specific over-narrowing introduced while removing the
unbound-receiver defect, and each one caught a real regression before it shipped:

| Probe | Shapes it guards |
|---|---|
| `ssrf_positive_control.py` (+ `pc_*` per-source variants) | HTTP client held on `self` and built in `__init__`, incl. `self._c = injected or httpx.AsyncClient(...)`; local client; module-qualified call |
| `express_xss_positive_control.js` | handler behind middleware (`app.get(p, auth, h)`); handler passed by reference |
| `express_sqli_positive_control.js` | db handle from `require()`; connection held on `this` |
| `jquery_positive_control.js` | traversal chains `$(s).find(x).html()`; `this.$el` cached selection |
| `go_sqli_positive_control.go` | interface-typed handle; struct field declared in another file |

Run one against a rule:

    semgrep --test <dir containing the rule .yaml and the probe, renamed to share its stem>

`ok:` lines are shapes the binding is supposed to exclude; `ruleid:` lines must keep firing.
A probe that starts passing trivially is a probe that has stopped testing anything — check the
rule's own sources still match the probe's idiom (an aiohttp rule needs `async def` handlers).
