const Koa = require('koa');
const Router = require('@koa/router');
const escapeHtml = require('escape-html');
const he = require('he');
const validator = require('validator');
const DOMPurify = require('dompurify');

const app = new Koa();
const router = new Router();

router.get('/vulnerable', async (ctx) => {
  ctx.type = 'html';
  // ruleid: vygl.javascript.koa.reflected-xss-ctx-body
  ctx.body = '<h1>Hello ' + ctx.query.name + '</h1>';

  // ruleid: vygl.javascript.koa.reflected-xss-ctx-body
  ctx.response.body = `<p>${ctx.request.body.comment}</p>`;
});

router.get('/raw-write', async (ctx) => {
  ctx.type = 'html';
  // ruleid: vygl.javascript.koa.reflected-xss-ctx-body
  ctx.res.write(`<div>${ctx.params.id}</div>`);
  ctx.res.end();
});

router.get('/cookie', async (ctx) => {
  ctx.type = 'html';
  // ruleid: vygl.javascript.koa.reflected-xss-ctx-body
  ctx.body = '<div>' + ctx.cookies.get('theme') + '</div>';
});

router.get('/rendered', async (ctx) => {
  // ruleid: vygl.javascript.koa.reflected-xss-ctx-body
  await ctx.render('profile', { bio: ctx.query.bio });
});

router.get('/url', async (ctx) => {
  ctx.type = 'html';
  // ruleid: vygl.javascript.koa.reflected-xss-ctx-body
  ctx.body = '<div>Path: ' + ctx.path + '</div>';
});

router.get('/ip', async (ctx) => {
  ctx.type = 'html';
  // ruleid: vygl.javascript.koa.reflected-xss-ctx-body
  ctx.body = '<div>IP: ' + ctx.ip + '</div>';
});

router.get('/header', async (ctx) => {
  ctx.type = 'html';
  // ruleid: vygl.javascript.koa.reflected-xss-ctx-body
  ctx.body = '<div>Host: ' + ctx.get('host') + '</div>';
});

// ---- ok: escaped / sanitized flows ----

router.get('/escaped', async (ctx) => {
  // ok: vygl.javascript.koa.reflected-xss-ctx-body
  ctx.body = '<h1>Hello ' + escapeHtml(ctx.query.name) + '</h1>';
});

router.get('/he-encoded', async (ctx) => {
  // ok: vygl.javascript.koa.reflected-xss-ctx-body
  ctx.body = '<h1>Hello ' + he.encode(ctx.query.name) + '</h1>';
});

router.get('/validator-escaped', async (ctx) => {
  // ok: vygl.javascript.koa.reflected-xss-ctx-body
  ctx.body = '<h1>Hello ' + validator.escape(ctx.query.name) + '</h1>';
});

router.get('/uri-encoded', async (ctx) => {
  // ok: vygl.javascript.koa.reflected-xss-ctx-body
  ctx.body = '<a href="/?q=' + encodeURIComponent(ctx.query.q) + '">link</a>';
});

router.get('/purified', async (ctx) => {
  // ok: vygl.javascript.koa.reflected-xss-ctx-body
  ctx.body = DOMPurify.sanitize(ctx.request.body.html);
});

// ---- ok: ctx-shaped access on a NON-ctx object at top level (old unanchored rule would flag) ----
const cfg = loadConfig();
cfg.type = 'html';
// ok: vygl.javascript.koa.reflected-xss-ctx-body
cfg.body = '<h1>Hello ' + cfg.query.name + '</h1>';

// Broad by design: a tainted value assigned to ctx.body is flagged even when the
// body is an object Koa serializes as JSON (no HTML context). The downstream
// LLM filter prunes these; recall is preferred over precision here.
router.get('/json', async (ctx) => {
  // todoruleid: vygl.javascript.koa.reflected-xss-ctx-body
  ctx.body = { name: ctx.query.name };
});

app.use(router.routes());
module.exports = app;

// --- precision audit ---
// A one- or two-parameter callback is not a Koa middleware: `s.query` /
// `item.params` are fields of domain objects, not of the Koa context.
function replay(savedSearches) {
  savedSearches.forEach((s) => {
    // ok: vygl.javascript.koa.reflected-xss-ctx-body
    ctx2.res.write(s.query.text);
  });
  return savedSearches.map((item, next) => {
    // ok: vygl.javascript.koa.reflected-xss-ctx-body
    ctx2.res.write(item.params.id);
    return next;
  });
}

router.get("/plain", async (ctx) => {
  // a non-HTML response type is not rendered by the browser
  ctx.type = "text/plain";
  // ok: vygl.javascript.koa.reflected-xss-ctx-body
  ctx.body = "you sent " + ctx.query.q;
});
router.get("/explicit-html", async (ctx) => {
  ctx.type = "text/html";
  // ruleid: vygl.javascript.koa.reflected-xss-ctx-body
  ctx.body = "<p>" + ctx.query.q + "</p>";
});

// --- review pass: types a browser still executes script in ---
router.get("/svg", async (ctx) => {
  ctx.type = "image/svg+xml";
  // ruleid: vygl.javascript.koa.reflected-xss-ctx-body
  ctx.body = "<svg xmlns='http://www.w3.org/2000/svg'>" + ctx.query.q + "</svg>";
});
router.get("/xml", async (ctx) => {
  ctx.type = "xml";
  // ruleid: vygl.javascript.koa.reflected-xss-ctx-body
  ctx.body = "<doc>" + ctx.query.q + "</doc>";
});

// --- review pass: inline registration behind middleware, request parameter not conventionally named ---
router.get("/mw-hello", requireLogin, async (c) => {
  // ruleid: vygl.javascript.koa.reflected-xss-ctx-body
  c.body = "<h1>Hello " + c.query.name + "</h1>";
});
