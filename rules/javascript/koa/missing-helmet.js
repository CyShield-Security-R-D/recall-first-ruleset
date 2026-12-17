const Koa = require('koa');

// ruleid: vygl.javascript.koa.missing-helmet
const app = new Koa();
app.use(async (ctx) => { ctx.body = 'hi'; });
app.listen(3000);

// --- precision audit: true negatives (the fixture had none) ---
const helmet = require('koa-helmet');

// ok: vygl.javascript.koa.missing-helmet
const hardened = new Koa();
hardened.use(helmet());
hardened.listen(3001);
