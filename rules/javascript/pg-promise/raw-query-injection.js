const express = require("express");

// --- precision audit (library gate) ---
// This block sits BEFORE pg-promise is loaded, i.e. it behaves like a file that
// never loads a PostgreSQL client.
function vyglGateProbe(req, res, es, registry, store) {
  // `.query()` / `.one()` on an unrelated object (a search client, a registry)
  // is not a PostgreSQL call.
  // ok: vygl.javascript.pg-promise.raw-query-injection
  es.query("name:" + req.query.name);
  // ok: vygl.javascript.pg-promise.raw-query-injection
  registry.one("key-" + req.params.id);
  // A conventionally named handle injected from another module is still a sink.
  // ruleid: vygl.javascript.pg-promise.raw-query-injection
  db.query("SELECT * FROM t WHERE id = " + req.params.id);
  // Method names only a PostgreSQL client has need no binding.
  // ruleid: vygl.javascript.pg-promise.raw-query-injection
  store.oneOrNone("SELECT * FROM t WHERE id = " + req.params.id);
  res.end();
}
// --- end precision audit (library gate) ---

const pgp = require("pg-promise")();
const db = pgp("postgres://localhost/app");
const app = express();

app.get("/any", async (req, res) => {
  // ruleid: vygl.javascript.pg-promise.raw-query-injection
  const rows = await db.any("SELECT * FROM users WHERE id = " + req.query.id);
  res.json(rows);
});

app.get("/one", async (req, res) => {
  // ruleid: vygl.javascript.pg-promise.raw-query-injection
  const row = await db.one(`SELECT * FROM users WHERE name = '${req.params.name}'`);
  res.json(row);
});

app.get("/none", async (req, res) => {
  // ruleid: vygl.javascript.pg-promise.raw-query-injection
  await db.none("DELETE FROM users WHERE id = " + req.body.id);
  res.end();
});

app.get("/manyOrNone", async (req, res) => {
  // ruleid: vygl.javascript.pg-promise.raw-query-injection
  const rows = await db.manyOrNone("SELECT * FROM t WHERE c = " + req.query.c);
  res.json(rows);
});

app.get("/result", async (req, res) => {
  // ruleid: vygl.javascript.pg-promise.raw-query-injection
  const r = await db.result("UPDATE t SET x = " + req.body.x);
  res.json(r);
});

app.get("/slonik-unsafe", async (req, res) => {
  // ruleid: vygl.javascript.pg-promise.raw-query-injection
  const rows = await pool.query(sql.unsafe("SELECT * FROM t WHERE c = " + req.query.c));
  res.json(rows);
});

app.get("/objection-whereraw", async (req, res) => {
  // ruleid: vygl.javascript.pg-promise.raw-query-injection
  const rows = await User.query().whereRaw("name = '" + req.query.name + "'");
  res.json(rows);
});

app.get("/safe-positional", async (req, res) => {
  // ok: vygl.javascript.pg-promise.raw-query-injection
  const rows = await db.any("SELECT * FROM users WHERE id = $1", [req.query.id]);
  res.json(rows);
});

app.get("/safe-named", async (req, res) => {
  // ok: vygl.javascript.pg-promise.raw-query-injection
  const rows = await db.any("SELECT * FROM users WHERE id = ${id}", { id: req.query.id });
  res.json(rows);
});

app.get("/safe-static", async (req, res) => {
  // ok: vygl.javascript.pg-promise.raw-query-injection
  const rows = await db.any("SELECT count(*) FROM users");
  res.json(rows);
});

app.get("/safe-num", async (req, res) => {
  // ok: vygl.javascript.pg-promise.raw-query-injection
  const rows = await db.any("SELECT * FROM users WHERE id = " + Number(req.query.id));
  res.json(rows);
});

// A config object with request-shaped keys, used at module top level (no handler).
const staticCfg = { query: { id: "1" } };
// ok: vygl.javascript.pg-promise.raw-query-injection
const bootstrap = db.any("SELECT * FROM users WHERE id = " + staticCfg.query.id);

module.exports = app;

// A two-parameter collection callback is not an Express handler (its first
// parameter merely has a `.body` property), and an Array.prototype.map
// callback is not SQL text.
function renderComments(rawComments) {
  // ok: vygl.javascript.pg-promise.raw-query-injection
  return rawComments.map((comment, index) => {
    return { id: index, text: comment.body.text };
  });
}

// A local variable or parameter that happens to be called `args` / `input`
// outside a GraphQL resolver signature is not request data.
function tokenize(args) {
  // ok: vygl.javascript.pg-promise.raw-query-injection
  return db.any("SELECT " + args.columns + " FROM tokens");
}

// GraphQL resolver arguments (second positional parameter) are request data.
const resolvers = {
  Query: {
    user: async (_parent, args, ctx) => {
      // ruleid: vygl.javascript.pg-promise.raw-query-injection
      return db.one("SELECT * FROM users WHERE id = " + args.id);
    },
    safeUser: async (_parent, args, ctx) => {
      // ok: vygl.javascript.pg-promise.raw-query-injection
      return db.one("SELECT * FROM users WHERE id = $1", [args.id]);
    },
  },
};

// Inline route registration keeps the request anchored whatever the
// parameter is called.
app.post("/odd-names", async (q, s) => {
  // ruleid: vygl.javascript.pg-promise.raw-query-injection
  s.json(await db.any("SELECT * FROM t WHERE c = " + q.body.c));
});

// Injected data-access handles in a file that loads no database library.
class ReportController {
  async find(req, res) {
    // ruleid: vygl.javascript.pg-promise.raw-query-injection
    const a = await this.dataSource.query("SELECT * FROM r WHERE id = " + req.params.id);
    // ruleid: vygl.javascript.pg-promise.raw-query-injection
    const b = await this.repo.query("SELECT * FROM r WHERE owner = '" + req.query.owner + "'");
    // A collection helper with the same method name as a pg-promise call:
    // the function sits where pg-promise expects the values.
    // ok: vygl.javascript.pg-promise.raw-query-injection
    const c = _.map(req.body.items, (it) => it.id);
    res.json([a, b, c]);
  }
}

// Field resolver whose parent is named after its type and whose context is
// destructured: still the (parent, args, context) resolver signature.
const vyglFieldResolvers = {
  User: {
    posts: async (user, args, { db }) => {
      // ruleid: vygl.javascript.pg-promise.raw-query-injection
      return db.any("SELECT * FROM posts WHERE title = '" + args.title + "'");
    },
    // a two-parameter helper whose second parameter happens to be called args
    // is not a resolver
    format: (cmd, args) => {
      // ok: vygl.javascript.pg-promise.raw-query-injection
      return db.any("SELECT * FROM audit WHERE cmd = '" + args.name + "'");
    },
  },
};

// AWS-Lambda-style handler: the request arrives as `event`, next to `context`.
exports.vyglLambdaHandler = async (event, context) => {
  // ruleid: vygl.javascript.pg-promise.raw-query-injection
  await db.none("DELETE FROM users WHERE id = " + event.body.id);
  context.end();
};

// A collection callback over records that are merely called `event` is not a handler.
function vyglNotALambdaHandler(calendarEvents) {
  calendarEvents.forEach(async (event, index) => {
  // ok: vygl.javascript.pg-promise.raw-query-injection
  await db.none("DELETE FROM users WHERE id = " + event.body.id);
  context.end();
  });
}
