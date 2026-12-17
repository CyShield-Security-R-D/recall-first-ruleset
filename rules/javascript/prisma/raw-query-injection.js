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
