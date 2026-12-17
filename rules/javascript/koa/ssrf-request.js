const Koa = require("koa");
const Router = require("@koa/router");
const axios = require("axios");
const got = require("got");
const superagent = require("superagent");
const undici = require("undici");
const http = require("http");

const app = new Koa();
const router = new Router();

router.get("/fetch-url", async (ctx) => {
  // ruleid: vygl.javascript.koa.ssrf-request
  const r = await axios.get(ctx.query.url);
  ctx.body = r.data;
});

router.post("/fetch-body", async (ctx) => {
  // ruleid: vygl.javascript.koa.ssrf-request
  await fetch(ctx.request.body.target);
});

router.post("/fetch-got", async (ctx) => {
  // ruleid: vygl.javascript.koa.ssrf-request
  const r = await got.post(ctx.request.body.endpoint);
  ctx.body = r.body;
});

router.get("/fetch-superagent", async (ctx) => {
  // ruleid: vygl.javascript.koa.ssrf-request
  const r = await superagent.get(ctx.header["x-callback"]);
  ctx.body = r.body;
});

router.get("/fetch-undici", async (ctx) => {
  // ruleid: vygl.javascript.koa.ssrf-request
  const { body } = await undici.request(ctx.query.endpoint);
  ctx.body = await body.text();
});

router.get("/fetch-http", async (ctx) => {
  const target = ctx.request.params.host;
  // ruleid: vygl.javascript.koa.ssrf-request
  http.get(target, (r) => {
    ctx.body = r;
  });
});

router.get("/fetch-header", async (ctx) => {
  // ruleid: vygl.javascript.koa.ssrf-request
  const r = await axios.get(ctx.get("X-Callback-Url"));
  ctx.body = r.data;
});

const refreshFrom = async (registry) => {
  // ok: vygl.javascript.koa.ssrf-request
  await axios.get(registry.get("primary"));
};

router.get("/safe", async (ctx) => {
  // ok: vygl.javascript.koa.ssrf-request
  await axios.get("https://api.internal/health");
});

// ---- ok: ctx-shaped access on a NON-ctx object at top level (old unanchored rule would flag) ----
const cfg = loadConfig();
// ok: vygl.javascript.koa.ssrf-request
axios.get(cfg.query.url);

app.use(router.routes());
module.exports = app;

// --- precision audit ---
// A one- or two-parameter callback is not a Koa middleware: `s.query` /
// `item.params` are fields of domain objects, not of the Koa context.
function replay(savedSearches) {
  savedSearches.forEach((s) => {
    // ok: vygl.javascript.koa.ssrf-request
    fetch(s.query.text);
  });
  return savedSearches.map((item, next) => {
    // ok: vygl.javascript.koa.ssrf-request
    fetch(item.params.id);
    return next;
  });
}

router.post("/notify", async (ctx) => {
  // tainted BODY posted to a fixed URL is not SSRF
  // ok: vygl.javascript.koa.ssrf-request
  await axios.post(HOOK_BASE + "/notify", { text: ctx.request.body.text });
  // ok: vygl.javascript.koa.ssrf-request
  await fetch(HOOK_BASE + "/notify", { method: "POST", body: JSON.stringify(ctx.request.body) });
});

// --- review pass: inline registration behind middleware, request parameter not conventionally named ---
router.get("/mw-fetch", requireLogin, async (c) => {
  // ruleid: vygl.javascript.koa.ssrf-request
  const r = await axios.get(c.query.url);
  c.body = r.data;
});

// --- AWS-Lambda-style handler: `(event, context)` receives the HTTP request as `event` ---
exports.lambdaHandler = async (event, context) => {
  // ruleid: vygl.javascript.koa.ssrf-request
  const r = await axios.get(event.headers['x-callback-url']);
  return r.data;
};

// an `(event, index)` collection callback of the same shape is not a handler
auditEvents.forEach(async (event, index) => {
  // ok: vygl.javascript.koa.ssrf-request
  const r = await axios.get(event.headers['x-callback-url']);
  return r.data;
});
