const express = require("express");
const { sql } = require("drizzle-orm");
const { db } = require("./db");
const app = express();

app.get("/users", async (req, res) => {
  // ruleid: vygl.javascript.drizzle.sql-raw-injection
  const rows = await db.execute(sql.raw("SELECT * FROM users WHERE id = " + req.query.id));
  res.json(rows);
});

app.get("/order", async (req, res) => {
  // ruleid: vygl.javascript.drizzle.sql-raw-injection
  const frag = sql.raw(`ORDER BY ${req.query.sort}`);
  const rows = await db.execute(sql`SELECT * FROM users ${frag}`);
  res.json(rows);
});

app.get("/run", async (req, res) => {
  // ruleid: vygl.javascript.drizzle.sql-raw-injection
  const rows = await db.run(sql.raw("SELECT * FROM t WHERE c = " + req.params.c));
  res.json(rows);
});

app.get("/safe-tagged", async (req, res) => {
  // ok: vygl.javascript.drizzle.sql-raw-injection
  const rows = await db.execute(sql`SELECT * FROM users WHERE id = ${req.query.id}`);
  res.json(rows);
});

app.get("/safe-static-raw", async (req, res) => {
  // ok: vygl.javascript.drizzle.sql-raw-injection
  const rows = await db.execute(sql.raw("SELECT count(*) FROM users"));
  res.json(rows);
});

app.get("/safe-num", async (req, res) => {
  // ok: vygl.javascript.drizzle.sql-raw-injection
  const rows = await db.execute(sql.raw("SELECT * FROM users WHERE id = " + Number(req.query.id)));
  res.json(rows);
});

// A config object with request-shaped keys, used at module top level (no handler).
const staticCfg = { query: { id: "1" } };
// ok: vygl.javascript.drizzle.sql-raw-injection
const bootstrap = db.execute(sql.raw("SELECT * FROM users WHERE id = " + staticCfg.query.id));

module.exports = app;

// --- precision audit ---
// A two-parameter callback is not an Express handler, and a local variable
// that is merely NAMED `args` / `input` is not GraphQL resolver input.
function summarise(comments, cli) {
  const args = cli.parse();
  // ok: vygl.javascript.drizzle.sql-raw-injection
  const byFlag = sql.raw("ORDER BY " + args.sort);
  return comments.map((comment, index) => {
    // ok: vygl.javascript.drizzle.sql-raw-injection
    return sql.raw("-- " + comment.body);
  });
}
const resolvers = {
  Query: {
    users: (parent, args, ctx) => {
      // ruleid: vygl.javascript.drizzle.sql-raw-injection
      return db.execute(sql.raw("SELECT * FROM users ORDER BY " + args.sort));
    },
  },
};

// --- review pass 2: router.route(path).verb(handler) with unconventional parameter names ---
router.route("/review-chain").get(listAll).post(async (q, s) => {
  // ruleid: vygl.javascript.drizzle.sql-raw-injection
  const rows = await db.execute(sql.raw("SELECT * FROM users WHERE id = " + q.query.id));
  s.json(rows);
});

// --- review pass 2: inline registration, parameters not called req/res ---
app.post("/review-inline", requireLogin, async (q, s) => {
  // ruleid: vygl.javascript.drizzle.sql-raw-injection
  const rows = await db.execute(sql.raw("SELECT * FROM users WHERE id = " + q.query.id));
  s.json(rows);
});

// --- review pass 2: Koa app.use middleware, context parameter not called ctx ---
app.use(async (c, next) => {
  // ruleid: vygl.javascript.drizzle.sql-raw-injection
  c.state.rows = await db.execute(sql.raw("SELECT * FROM t WHERE a = '" + c.query.a + "'"));
  await next();
});

// --- review pass 2: GraphQL field resolvers whose parent is named after its type ---
const reviewResolvers = {
  User: {
    posts: (user, { orderBy }, { db }) => {
      // ruleid: vygl.javascript.drizzle.sql-raw-injection
      return db.execute(sql.raw("SELECT * FROM posts ORDER BY " + orderBy));
    },
    drafts: (user, args) => {
      // ruleid: vygl.javascript.drizzle.sql-raw-injection
      return db.execute(sql.raw("SELECT * FROM drafts ORDER BY " + args.orderBy));
    },
  },
};
// a lower-case handler table is not a resolver map
const reviewToolHandlers = {
  run: (cmd, args) => {
    // ok: vygl.javascript.drizzle.sql-raw-injection
    return db.execute(sql.raw("SELECT * FROM t ORDER BY " + args));
  },
};

// --- review pass 3: inline handler passed through a wrapper, parameters not called req/res ---
router.get('/review-wrapped', requireLogin, catchAsync(async (q, s) => {
  // ruleid: vygl.javascript.drizzle.sql-raw-injection
  const rows = await db.execute(sql.raw("SELECT * FROM users WHERE id = " + q.query.id));
  s.json(rows);
}));
// a wrapped callback outside a route registration is not a request handler
queue.process('review-job', catchAsync(async (job, done) => {
  // ok: vygl.javascript.drizzle.sql-raw-injection
  const rows = await db.execute(sql.raw("SELECT * FROM users WHERE id = " + job.query.id));
  done.json(rows);
}));

// --- AWS-Lambda-style handler: `(event, context)` receives the HTTP request as `event` ---
exports.lambdaHandler = async (event, context) => {
  const payload = JSON.parse(event.body);
  // ruleid: vygl.javascript.drizzle.sql-raw-injection
  const rows = await db.execute(sql.raw("SELECT * FROM users WHERE id = " + payload.id));
  return rows;
};

// an `(event, index)` collection callback of the same shape is not a handler
auditEvents.forEach(async (event, index) => {
  const payload = JSON.parse(event.body);
  // ok: vygl.javascript.drizzle.sql-raw-injection
  const rows = await db.execute(sql.raw("SELECT * FROM users WHERE id = " + payload.id));
  return rows;
});
