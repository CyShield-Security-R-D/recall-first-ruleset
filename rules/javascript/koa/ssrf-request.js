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
