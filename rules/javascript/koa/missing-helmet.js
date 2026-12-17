const Koa = require('koa');

// ruleid: vygl.javascript.koa.missing-helmet
const app = new Koa();
app.use(async (ctx) => { ctx.body = 'hi'; });
app.listen(3000);
