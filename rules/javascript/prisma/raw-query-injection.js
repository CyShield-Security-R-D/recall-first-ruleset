const express = require("express");
const { PrismaClient, Prisma } = require("@prisma/client");
const prisma = new PrismaClient();
const app = express();

app.get("/query-unsafe", async (req, res) => {
  // ruleid: vygl.javascript.prisma.raw-query-injection
  const rows = await prisma.$queryRawUnsafe("SELECT * FROM users WHERE id = " + req.query.id);
  res.json(rows);
});

app.post("/exec-unsafe", async (req, res) => {
  // ruleid: vygl.javascript.prisma.raw-query-injection
  await prisma.$executeRawUnsafe(`DELETE FROM users WHERE name = '${req.body.name}'`);
  res.end();
});

app.get("/raw-helper", async (req, res) => {
  // ruleid: vygl.javascript.prisma.raw-query-injection
  const frag = Prisma.raw("ORDER BY " + req.query.sort);
  const rows = await prisma.$queryRaw`SELECT * FROM users ${frag}`;
  res.json(rows);
});

app.get("/sql-raw-helper", async (req, res) => {
  // ruleid: vygl.javascript.prisma.raw-query-injection
  const frag = Prisma.sql.raw("LIMIT " + req.query.n);
  const rows = await prisma.$queryRaw`SELECT * FROM users ${frag}`;
  res.json(rows);
});

app.get("/safe-unsafe-param", async (req, res) => {
  // ok: vygl.javascript.prisma.raw-query-injection
  const rows = await prisma.$queryRawUnsafe("SELECT * FROM users WHERE id = $1", req.query.id);
  res.json(rows);
});

app.get("/safe-tagged", async (req, res) => {
  // ok: vygl.javascript.prisma.raw-query-injection
  const rows = await prisma.$queryRaw`SELECT * FROM users WHERE id = ${req.query.id}`;
  res.json(rows);
});

app.get("/safe-static", async (req, res) => {
  // ok: vygl.javascript.prisma.raw-query-injection
  const rows = await prisma.$queryRawUnsafe("SELECT count(*) FROM users");
  res.json(rows);
});

app.get("/safe-num", async (req, res) => {
  // ok: vygl.javascript.prisma.raw-query-injection
  const rows = await prisma.$queryRawUnsafe("SELECT * FROM users WHERE id = " + Number(req.query.id));
  res.json(rows);
});

// A config object with request-shaped keys, used at module top level (no handler).
const staticCfg = { query: { id: "1" } };
// ok: vygl.javascript.prisma.raw-query-injection
const bootstrap = prisma.$queryRawUnsafe("SELECT * FROM users WHERE id = " + staticCfg.query.id);

module.exports = app;

// A two-parameter collection callback is not an Express handler: its first
// parameter merely has a `.body` property.
function archiveComments(comments) {
  comments.forEach((comment, index) => {
    // ok: vygl.javascript.prisma.raw-query-injection
    prisma.$executeRawUnsafe("INSERT INTO archive VALUES (" + comment.body.id + ")");
  });
}

// A parameter that happens to be called `args` outside a GraphQL resolver
// signature is not request data.
function runReport(args) {
  // ok: vygl.javascript.prisma.raw-query-injection
  return prisma.$queryRawUnsafe("SELECT " + args.columns + " FROM report");
}

// GraphQL resolver arguments (second positional parameter) are request data.
const resolvers = {
  Query: {
    user: async (_parent, args, ctx) => {
      // ruleid: vygl.javascript.prisma.raw-query-injection
      return prisma.$queryRawUnsafe("SELECT * FROM users WHERE id = " + args.id);
    },
  },
};

// `.raw()` on a receiver that is not the Prisma namespace (a knex handle, a
// template helper) belongs to other rules.
app.get("/not-prisma-raw", async (req, res) => {
  // ok: vygl.javascript.prisma.raw-query-injection
  const frag = knex.raw("lower(" + req.query.col + ")");
  // ok: vygl.javascript.prisma.raw-query-injection
  const text = tpl.raw(req.query.text);
  res.json({ frag, text });
});

// Field resolver whose parent is named after its type and whose context is
// destructured: still the (parent, args, context) resolver signature.
const vyglFieldResolvers = {
  User: {
    posts: async (user, args, { db }) => {
      // ruleid: vygl.javascript.prisma.raw-query-injection
      return db.$queryRawUnsafe("SELECT * FROM posts WHERE title = '" + args.title + "'");
    },
    // a two-parameter helper whose second parameter happens to be called args
    // is not a resolver
    format: (cmd, args) => {
      // ok: vygl.javascript.prisma.raw-query-injection
      return auditDb.$queryRawUnsafe("SELECT * FROM audit WHERE cmd = '" + args.name + "'");
    },
  },
};

// AWS-Lambda-style handler: the request arrives as `event`, next to `context`.
exports.vyglLambdaHandler = async (event, context) => {
  // ruleid: vygl.javascript.prisma.raw-query-injection
  await prisma.$executeRawUnsafe(`DELETE FROM users WHERE name = '${event.body.name}'`);
  context.end();
};

// A collection callback over records that are merely called `event` is not a handler.
function vyglNotALambdaHandler(calendarEvents) {
  calendarEvents.forEach(async (event, index) => {
  // ok: vygl.javascript.prisma.raw-query-injection
  await prisma.$executeRawUnsafe(`DELETE FROM users WHERE name = '${event.body.name}'`);
  context.end();
  });
}
