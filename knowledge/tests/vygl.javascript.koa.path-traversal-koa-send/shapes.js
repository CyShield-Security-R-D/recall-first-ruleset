// Semantic tests for vygl.javascript.koa.path-traversal-koa-send (spec revision 1).
// ruleid/ok: every engine; ruleid(<engine>)/ok(<engine>): one engine;
// todoruleid: documented false negative; todook: documented false positive.
import Koa from "koa";
import Router from "@koa/router";
import send from "koa-send";
import fs from "fs";
import path from "path";

const app = new Koa();
const router = new Router();
const BASE = path.resolve("static");

router.get("/raw", async (ctx) => {
  // ruleid: vygl.javascript.koa.path-traversal-koa-send
  ctx.body = fs.readFileSync(path.join(BASE, ctx.query.file));
});

router.get("/noroot", async (ctx) => {
  // ruleid: vygl.javascript.koa.path-traversal-koa-send
  await send(ctx, ctx.query.file);
});

app.use(async (ctx) => {
  // todook: vygl.javascript.koa.path-traversal-koa-send
  await send(ctx, ctx.path, { root: BASE });
});

router.get("/basename", async (ctx) => {
  // ok: vygl.javascript.koa.path-traversal-koa-send
  ctx.body = fs.readFileSync(path.join(BASE, path.basename(ctx.query.file)));
});

app.use(router.routes());
