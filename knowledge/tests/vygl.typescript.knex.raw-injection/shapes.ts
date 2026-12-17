// Semantic tests for vygl.typescript.knex.raw-injection (spec revision 1).
// ruleid/ok: every engine; ruleid(<engine>)/ok(<engine>): one engine;
// todoruleid: documented false negative; todook: documented false positive.
import express from "express";
import knexFactory from "knex";

const app = express();
const knex = knexFactory({ client: "pg" });

app.get("/users", async (req, res) => {
  // ruleid: vygl.typescript.knex.raw-injection
  res.json(await knex("users").whereRaw(`name = '${req.query.name}'`));
});

app.get("/sorted", async (req, res) => {
  // ruleid: vygl.typescript.knex.raw-injection
  res.json(await knex("users").orderByRaw(String(req.query.sort)));
});

app.get("/raw", async (req, res) => {
  // ruleid: vygl.typescript.knex.raw-injection
  res.json(await knex.raw("SELECT * FROM users WHERE team = '" + req.body.team + "'"));
});

app.get("/bound", async (req, res) => {
  // ok: vygl.typescript.knex.raw-injection
  res.json(await knex.raw("SELECT * FROM users WHERE name = ?", [req.query.name]));
});

app.get("/identifier", async (req, res) => {
  // ok: vygl.typescript.knex.raw-injection
  res.json(await knex.raw("SELECT ?? FROM users", [req.query.col]));
});

app.get("/builder", async (req, res) => {
  // ok: vygl.typescript.knex.raw-injection
  res.json(await knex("users").where({ name: req.query.name }));
});

app.get("/allowlisted", async (req, res) => {
  const col = ["name", "created_at"].includes(String(req.query.sort)) ? String(req.query.sort) : "name";
  // todook: vygl.typescript.knex.raw-injection
  res.json(await knex("users").orderByRaw(col + " desc"));
});
