const Router = require('@koa/router');
const router = new Router();

router.get('/u/:id', async (ctx) => {
  // ruleid: vygl.javascript.koa.sql-injection
  const rows = await db.query('SELECT * FROM users WHERE id = ' + ctx.params.id);
  ctx.body = rows;
});

router.post('/search', async (ctx) => {
  const term = ctx.request.body.term;
  // ruleid: vygl.javascript.koa.sql-injection
  await db.execute(`SELECT * FROM t WHERE name = '${term}'`);
});

router.get('/q', async (ctx) => {
  // ruleid: vygl.javascript.koa.sql-injection
  await sequelize.query('SELECT * FROM t WHERE c = ' + ctx.query.c);
});

router.get('/raw', async (ctx) => {
  // ruleid: vygl.javascript.koa.sql-injection
  await knex.raw('SELECT * FROM t WHERE c = ' + ctx.query.c);
});

router.get('/sqlite/:id', async (ctx) => {
  // ruleid: vygl.javascript.koa.sql-injection
  ctx.body = sqlite.prepare('SELECT * FROM users WHERE id = ' + ctx.params.id).all();
});

router.get('/header', async (ctx) => {
  // ruleid: vygl.javascript.koa.sql-injection
  await db.run("INSERT INTO log(tok) VALUES('" + ctx.get('x-token') + "')");
});

router.get('/cookie', async (ctx) => {
  // ruleid: vygl.javascript.koa.sql-injection
  await db.all("SELECT * FROM s WHERE sid = '" + ctx.cookies.get('sid') + "'");
});

router.get('/whereRaw', async (ctx) => {
  // ruleid: vygl.javascript.koa.sql-injection
  await knex('t').whereRaw('name = ' + ctx.query.name);
});

router.get('/orderByRaw', async (ctx) => {
  // ruleid: vygl.javascript.koa.sql-injection
  await knex('t').orderByRaw(ctx.query.sort);
});

router.get('/joinRaw', async (ctx) => {
  // ruleid: vygl.javascript.koa.sql-injection
  await knex('t').joinRaw('JOIN ' + ctx.query.tbl + ' ON 1=1');
});

router.get('/prisma-unsafe', async (ctx) => {
  // ruleid: vygl.javascript.koa.sql-injection
  ctx.body = await prisma.$queryRawUnsafe('SELECT * FROM t WHERE c = ' + ctx.query.c);
});

router.get('/mssql', async (ctx) => {
  const request = pool.request();
  // ruleid: vygl.javascript.koa.sql-injection
  ctx.body = await request.batch('CREATE TABLE ' + ctx.request.body.name);
});

router.get('/each', async (ctx) => {
  // ruleid: vygl.javascript.koa.sql-injection
  sqlite.each('SELECT * FROM t WHERE c = ' + ctx.query.c, () => {});
});

router.get('/ok/:id', async (ctx) => {
  // ok: vygl.javascript.koa.sql-injection
  await db.query('SELECT * FROM users WHERE id = ?', [ctx.params.id]);
});

router.get('/ok-static', async (ctx) => {
  // ok: vygl.javascript.koa.sql-injection
  await db.query('SELECT count(*) FROM users');
});

// Benign Strapi-style helper: db.query(uid) is not driven by a Koa request ctx.
function migrate(uid) {
  // ok: vygl.javascript.koa.sql-injection
  const meta = strapi.db.query(uid).execute();
  return meta;
}
