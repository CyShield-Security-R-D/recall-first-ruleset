const express = require("express");
const axios = require("axios");
const got = require("got");
const superagent = require("superagent");
const needle = require("needle");
const phin = require("phin");
const undici = require("undici");
const http = require("http");
const app = express();

const ALLOWED_HOSTS = new Set(["api.internal.example.com"]);

// Basic axios.get from query param
app.get("/fetch", (req, res) => {
  // ruleid: vygl.javascript.express.ssrf-request
  axios.get(req.query.url).then((r) => res.send(r.data));
});

// fetch from body
app.post("/proxy", (req, res) => {
  // ruleid: vygl.javascript.express.ssrf-request
  fetch(req.body.target).then((r) => r.text()).then((t) => res.send(t));
});

// axios.post with body param
app.post("/relay", (req, res) => {
  // ruleid: vygl.javascript.express.ssrf-request
  axios.post(req.body.endpoint, { ping: true }).then((r) => res.json(r.data));
});

// got with params
app.get("/gotproxy", (req, res) => {
  // ruleid: vygl.javascript.express.ssrf-request
  got.get(req.params.target).then((r) => res.send(r.body));
});

// superagent with headers
app.get("/saget", (req, res) => {
  // ruleid: vygl.javascript.express.ssrf-request
  superagent.get(req.headers["x-callback-url"]).then((r) => res.json(r.body));
});

// needle with query param
app.get("/needle", (req, res) => {
  // ruleid: vygl.javascript.express.ssrf-request
  needle("get", req.query.url, (err, resp) => res.send(resp.body));
});

// needle.get with a URL built from request data (NodeGoat /research shape)
app.get("/research", (req, res) => {
  const url = req.query.url + req.query.symbol;
  // ruleid: vygl.javascript.express.ssrf-request
  needle.get(url, (err, resp) => res.send(resp.body));
});

// undici.request with body
app.get("/undici", async (req, res) => {
  // ruleid: vygl.javascript.express.ssrf-request
  const { body } = await undici.request(req.body.callbackUrl);
  res.send(await body.text());
});

// axios.request config
app.get("/axrequest", async (req, res) => {
  // ruleid: vygl.javascript.express.ssrf-request
  const r = await axios.request({ url: req.query.url, method: "get" });
  res.json(r.data);
});

// http.get with params
app.get("/httpget", (req, res) => {
  // ruleid: vygl.javascript.express.ssrf-request
  http.get(req.params.host, (r) => r.pipe(res));
});

// safe — constant URL, no user input
function safeInternalFetch() {
  // ok: vygl.javascript.express.ssrf-request
  axios.get("https://api.internal.example.com/data").then((r) => r.data);
}

// source-shaped access on a NON-request object, outside any handler:
// the old unanchored rule flagged this; the handler-anchored rule must not.
const cfg = loadConfig();
// ok: vygl.javascript.express.ssrf-request
axios.get(cfg.query.url);
