// Semantic tests for vygl.javascript.express.ssrf-request (spec revision 1).
// ruleid/ok: every engine; ruleid(<engine>)/ok(<engine>): one engine;
// todoruleid: documented false negative; todook: documented false positive.
const express = require("express");
const axios = require("axios");

const app = express();
const ALLOWED = new Set(["api.partner.example.com"]);
const SERVICES = { billing: "https://billing.partner.example.com/api" };

app.get("/fetch", async (req, res) => {
  // ruleid: vygl.javascript.express.ssrf-request
  const r = await axios.get(req.query.url);
  res.send(r.data);
});

app.post("/webhook", async (req, res) => {
  const target = `https://${req.body.host}/callback`;
  // ruleid: vygl.javascript.express.ssrf-request
  const r = await fetch(target, { method: "POST" });
  res.sendStatus(r.status);
});

async function preview(req, res) {
  // ruleid: vygl.javascript.express.ssrf-request
  const r = await fetch(req.query.link);
  res.send(await r.text());
}
app.get("/preview", preview);

app.get("/prefix", async (req, res) => {
  const url = String(req.query.url);
  if (!url.startsWith("https://api.partner.example.com")) return res.sendStatus(400);
  // ruleid: vygl.javascript.express.ssrf-request
  res.send((await axios.get(url)).data);
});

app.get("/allowlisted", async (req, res) => {
  const u = new URL(String(req.query.url));
  if (!ALLOWED.has(u.hostname)) return res.sendStatus(400);
  // todook: vygl.javascript.express.ssrf-request
  res.send((await axios.get(u.toString(), { maxRedirects: 0 })).data);
});

app.get("/service", async (req, res) => {
  const base = SERVICES[req.query.name];
  if (!base) return res.sendStatus(404);
  // todook: vygl.javascript.express.ssrf-request
  res.send((await axios.get(base)).data);
});

app.get("/client", async (req, res) => {
  const client = axios.create({ timeout: 5000 });
  // todoruleid: vygl.javascript.express.ssrf-request
  res.send((await client.get(req.query.url)).data);
});

app.get("/health", async (_req, res) => {
  // ok: vygl.javascript.express.ssrf-request
  res.send((await axios.get("https://api.partner.example.com/health")).data);
});
