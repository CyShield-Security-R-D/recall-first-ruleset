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

// --- precision audit ---
// A one- or two-parameter callback is not a Koa middleware: `s.query` /
// `item.params` are fields of domain objects, not of the Koa context.
function replay(savedSearches) {
  savedSearches.forEach((s) => {
    // ok: vygl.javascript.koa.sql-injection
    db.query("SELECT * FROM notes WHERE text = '" + s.query.text + "'");
  });
  return savedSearches.map((item, next) => {
    // ok: vygl.javascript.koa.sql-injection
    db.query("SELECT * FROM notes WHERE text = '" + item.params.id + "'");
    return next;
  });
}

// --- review pass: inline registration behind middleware, request parameter not conventionally named ---
router.get("/mw-users/:id", requireLogin, async (c) => {
  // ruleid: vygl.javascript.koa.sql-injection
  c.body = await db.query('SELECT * FROM users WHERE id = ' + c.params.id);
});

// --- review pass 2: app.use middleware, context parameter not called ctx ---
app.use(async (c, next) => {
  // ruleid: vygl.javascript.koa.sql-injection
  c.state.rows = await db.query("SELECT * FROM t WHERE a = '" + c.query.a + "'");
  await next();
});

// --- AWS-Lambda-style handler: `(event, context)` receives the HTTP request as `event` ---
exports.lambdaHandler = async (event, context) => {
  // ruleid: vygl.javascript.koa.sql-injection
  const rows = await db.query("SELECT * FROM users WHERE id = " + event.headers['x-user-id']);
  return rows;
};

// an `(event, index)` collection callback of the same shape is not a handler
auditEvents.forEach(async (event, index) => {
  // ok: vygl.javascript.koa.sql-injection
  const rows = await db.query("SELECT * FROM users WHERE id = " + event.headers['x-user-id']);
  return rows;
});
