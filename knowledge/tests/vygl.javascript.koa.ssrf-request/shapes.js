// Semantic tests for vygl.javascript.koa.ssrf-request (spec revision 2).
// ruleid/ok: every engine; ruleid(<engine>)/ok(<engine>): one engine;
// todoruleid: documented false negative; todook: documented false positive.
import Koa from "koa";
import Router from "@koa/router";
import axios from "axios";

const app = new Koa();
const router = new Router();

router.get("/fetch", async (ctx) => {
  // ruleid: vygl.javascript.koa.ssrf-request
  ctx.body = (await axios.get(ctx.query.url)).data;
});

router.post("/hook", async (ctx, next) => {
  // ruleid: vygl.javascript.koa.ssrf-request
  const r = await fetch(ctx.request.body.callback, { method: "POST" });
  ctx.status = r.status;
});

app.use(async (ctx, next) => {
  if (ctx.path === "/proxy") {
    // ruleid: vygl.javascript.koa.ssrf-request
    ctx.body = (await fetch("http://" + ctx.get("X-Upstream") + "/")).status;
  }
  await next();
});

router.get("/mirror", async (ctx) => {
  // ruleid: vygl.javascript.koa.ssrf-request
  ctx.body = (await axios.get(ctx.get("X-Mirror"))).data;
});

router.get("/health", async (ctx) => {
  // ok: vygl.javascript.koa.ssrf-request
  ctx.body = (await fetch("https://api.example.org/health")).status;
});

// `.get()` on something that is not the Koa context: a single-parameter helper is not a
// handler, so its argument's `.get()` must not become a source.
const upstreams = new Map([["docs", "https://docs.example.org"]]);
const refresh = async (table) => {
  // ok: vygl.javascript.koa.ssrf-request
  return fetch(table.get("docs"));
};

app.use(router.routes());
