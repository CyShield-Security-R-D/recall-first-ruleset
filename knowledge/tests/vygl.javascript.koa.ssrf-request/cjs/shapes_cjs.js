// Semantic tests for vygl.javascript.koa.ssrf-request: a CommonJS Koa app is analysed too.
// ruleid/ok: every engine; ruleid(<engine>)/ok(<engine>): one engine;
// todoruleid: documented false negative; todook: documented false positive.
const Koa = require("koa");
const axios = require("axios");

const app = new Koa();

app.use(async (ctx) => {
  // ruleid: vygl.javascript.koa.ssrf-request
  ctx.body = (await axios.get(ctx.query.url)).data;
});
