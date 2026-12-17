const express = require("express");

const router = express.Router();
const ALLOWED = new Set(["news.example.org"]);

router.get("/preview", async (req, res) => {
  const r = await fetch(req.query.url);
  res.json({ status: r.status });
});

router.get("/preview/safe", async (req, res) => {
  let u;
  try {
    u = new URL(String(req.query.url));
  } catch {
    return res.sendStatus(400);
  }
  if (u.protocol !== "https:" || !ALLOWED.has(u.hostname)) return res.sendStatus(400);
  const r = await fetch(u.toString(), { redirect: "manual" });
  res.json({ status: r.status });
});

module.exports = { router };
