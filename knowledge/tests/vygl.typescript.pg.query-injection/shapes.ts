// Semantic tests for vygl.typescript.pg.query-injection (spec revision 1).
// ruleid/ok: every engine; ruleid(<engine>)/ok(<engine>): one engine;
// todoruleid: documented false negative; todook: documented false positive.
import express, { Request, Response } from "express";
import { Pool } from "pg";

const app = express();
const pool = new Pool();
const USER_BY_ID = "SELECT id, name FROM users WHERE id = $1";

app.get("/users", async (req: Request, res: Response) => {
  // ruleid: vygl.typescript.pg.query-injection
  const r = await pool.query(`SELECT id, name FROM users WHERE name = '${req.query.name}'`);
  res.json(r.rows);
});

app.get("/by-concat", async (req, res) => {
  const sql = "SELECT * FROM orders WHERE status = '" + req.query.status + "'";
  // ruleid: vygl.typescript.pg.query-injection
  const r = await pool.query(sql);
  res.json(r.rows);
});

async function searchHandler(req: Request, res: Response) {
  const term = req.body.term;
  // ruleid: vygl.typescript.pg.query-injection
  const r = await pool.query("SELECT * FROM items WHERE title LIKE '%" + term + "%'");
  res.json(r.rows);
}
app.post("/search", searchHandler);

app.get("/param", async (req, res) => {
  // ok: vygl.typescript.pg.query-injection
  const r = await pool.query("SELECT id FROM users WHERE id = $1", [req.query.id]);
  res.json(r.rows);
});

app.get("/const-param", async (req, res) => {
  // ok: vygl.typescript.pg.query-injection
  const r = await pool.query(USER_BY_ID, [req.params.id]);
  res.json(r.rows);
});

app.get("/number", async (req, res) => {
  const id = Number(req.query.id);
  // ok: vygl.typescript.pg.query-injection
  const r = await pool.query("SELECT * FROM users WHERE id = " + id);
  res.json(r.rows);
});

app.get("/config-object", async (req, res) => {
  // todook: vygl.typescript.pg.query-injection
  const r = await pool.query({ text: "SELECT * FROM users WHERE id = $1", values: [req.query.id] });
  res.json(r.rows);
});

app.get("/sort", async (req, res) => {
  const column = ["name", "created_at"].includes(String(req.query.sort)) ? req.query.sort : "name";
  // todook: vygl.typescript.pg.query-injection
  const r = await pool.query("SELECT * FROM users ORDER BY " + column);
  res.json(r.rows);
});

function reducer(state: any, action: any) {
  // todook: vygl.typescript.pg.query-injection
  return pool.query("SELECT * FROM audit WHERE kind = '" + state.query + "'");
}

class UserRepository {
  constructor(private db: Pool) {}
  findByName(name: string) {
    // ruleid(opengrep): vygl.typescript.pg.query-injection
    // todoruleid(semgrep): vygl.typescript.pg.query-injection
    return this.db.query("SELECT * FROM users WHERE name = '" + name + "'");
  }
}
const repo = new UserRepository(pool);
app.get("/repo", async (req, res) => {
  res.json((await repo.findByName(String(req.query.name))).rows);
});

app.get("/health", async (_req, res) => {
  // ok: vygl.typescript.pg.query-injection
  res.json((await pool.query("SELECT 1")).rows);
});
