import express, { Request, Response } from "express";
import * as path from "path";
import * as fs from "fs";
import { Pool } from "pg";

export const router = express.Router();
const pool = new Pool();
const REPORTS = path.resolve("/srv/api/reports");

router.get("/users", async (req: Request, res: Response) => {
  const r = await pool.query("SELECT id, name FROM users WHERE team = '" + req.query.team + "'");
  res.json(r.rows);
});

router.get("/users/by-id", async (req: Request, res: Response) => {
  const r = await pool.query({ text: "SELECT id, name FROM users WHERE id = $1", values: [req.query.id] });
  res.json(r.rows);
});

router.get("/reports/raw", (req: Request, res: Response) => {
  res.send(fs.readFileSync(REPORTS + "/" + req.query.name, "utf8"));
});

router.get("/reports/file", (req: Request, res: Response) => {
  res.sendFile(String(req.query.name), { root: REPORTS });
});
