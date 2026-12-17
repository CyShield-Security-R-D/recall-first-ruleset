const express = require("express");

// --- precision audit (library gate) ---
// This block sits BEFORE mssql is loaded, i.e. it behaves like a file that never
// loads the driver.
function vyglGateProbe(req, res, es, pool) {
  // `.query()` on an unrelated object (a search client) is not an mssql call.
  // ok: vygl.javascript.mssql.request-query-injection
  es.query("name:" + req.query.name);
  // A Request built from a pool handle injected from another module is.
  // ruleid: vygl.javascript.mssql.request-query-injection
  pool.request().input("x", 1).query("SELECT * FROM t WHERE id = " + req.params.id);
  res.end();
}
// --- end precision audit (library gate) ---

const sql = require("mssql");
const app = express();

app.get("/user/:id", async (req, res) => {
  const pool = await sql.connect(config);
  const request = pool.request();
  // ruleid: vygl.javascript.mssql.request-query-injection
  const result = await request.query("SELECT * FROM users WHERE id = " + req.params.id);
  res.json(result.recordset);
});

app.post("/search", async (req, res) => {
  const request = new sql.Request();
  // ruleid: vygl.javascript.mssql.request-query-injection
  const result = await request.query(`SELECT * FROM products WHERE name = '${req.body.name}'`);
  res.json(result.recordset);
});

app.post("/create-table", async (req, res) => {
  const request = new sql.Request();
  // ruleid: vygl.javascript.mssql.request-query-injection
  await request.batch("CREATE TABLE " + req.body.name + " (id int)");
  res.end();
});

app.get("/safe", async (req, res) => {
  const request = new sql.Request();
  request.input("id", sql.Int, req.params.id);
  // ok: vygl.javascript.mssql.request-query-injection
  const result = await request.query("SELECT * FROM users WHERE id = @id");
  res.json(result.recordset);
});

app.get("/safe-static", async (req, res) => {
  const request = new sql.Request();
  // ok: vygl.javascript.mssql.request-query-injection
  const result = await request.query("SELECT count(*) FROM users");
  res.json(result.recordset);
});

app.get("/safe-num", async (req, res) => {
  const request = new sql.Request();
  // ok: vygl.javascript.mssql.request-query-injection
  const result = await request.query("SELECT * FROM users WHERE id = " + Number(req.params.id));
  res.json(result.recordset);
});

// A config object with request-shaped keys, used at module top level (no handler).
const staticCfg = { query: { id: "1" } };
const staticReq = new sql.Request();
// ok: vygl.javascript.mssql.request-query-injection
const bootstrap = staticReq.query("SELECT * FROM users WHERE id = " + staticCfg.query.id);

module.exports = app;

// A two-parameter collection callback is not an Express handler: its first
// parameter merely has a `.body` property.
function archiveComments(comments, request) {
  comments.forEach((comment, index) => {
    // ok: vygl.javascript.mssql.request-query-injection
    request.query("INSERT INTO archive VALUES (" + comment.body.id + ")");
  });
}

// A parameter that happens to be called `args` outside a GraphQL resolver
// signature is not request data.
function runReport(args, request) {
  // ok: vygl.javascript.mssql.request-query-injection
  return request.query("SELECT " + args.columns + " FROM report");
}

// GraphQL resolver arguments (second positional parameter) are request data.
const resolvers = {
  Query: {
    user: async (_parent, args, ctx) => {
      // ruleid: vygl.javascript.mssql.request-query-injection
      return new sql.Request().query("SELECT * FROM users WHERE id = " + args.id);
    },
  },
};

// Field resolver whose parent is named after its type and whose context is
// destructured: still the (parent, args, context) resolver signature.
const vyglFieldResolvers = {
  User: {
    posts: async (user, args, { pool }) => {
      // ruleid: vygl.javascript.mssql.request-query-injection
      return pool.request().query("SELECT * FROM posts WHERE title = '" + args.title + "'");
    },
    // a two-parameter helper whose second parameter happens to be called args
    // is not a resolver
    format: (cmd, args) => {
      // ok: vygl.javascript.mssql.request-query-injection
      return auditPool.request().query("SELECT * FROM audit WHERE cmd = '" + args.name + "'");
    },
  },
};

// AWS-Lambda-style handler: the request arrives as `event`, next to `context`.
exports.vyglLambdaHandler = async (event, context) => {
  const request = new sql.Request();
  // ruleid: vygl.javascript.mssql.request-query-injection
  const result = await request.query(`SELECT * FROM products WHERE name = '${event.body.name}'`);
  context.json(result.recordset);
};

// A collection callback over records that are merely called `event` is not a handler.
function vyglNotALambdaHandler(calendarEvents) {
  calendarEvents.forEach(async (event, index) => {
  const request = new sql.Request();
  // ok: vygl.javascript.mssql.request-query-injection
  const result = await request.query(`SELECT * FROM products WHERE name = '${event.body.name}'`);
  context.json(result.recordset);
  });
}
