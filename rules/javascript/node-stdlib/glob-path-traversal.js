const express = require("express");
const glob = require("glob");
const fg = require("fast-glob");
const globby = require("globby");
const path = require("path");

const app = express();
const BASE = "/var/www/uploads";

// --- glob() with user-supplied pattern ---
app.get("/search", (req, res) => {
  const pattern = req.query.pattern;
  // ruleid: vygl.javascript.node-stdlib.glob-path-traversal
  glob(pattern, (err, files) => res.json(files));
});

// --- glob.sync ---
app.get("/list", (req, res) => {
  // ruleid: vygl.javascript.node-stdlib.glob-path-traversal
  const files = glob.sync(BASE + "/" + req.query.filter);
  res.json(files);
});

// --- fast-glob fg() ---
app.get("/fg-search", async (req, res) => {
  // ruleid: vygl.javascript.node-stdlib.glob-path-traversal
  const files = await fg(req.query.pattern);
  res.json(files);
});

// --- fast-glob fg.sync ---
app.get("/fg-list", (req, res) => {
  // ruleid: vygl.javascript.node-stdlib.glob-path-traversal
  const files = fg.sync(path.join(BASE, req.query.dir) + "/**");
  res.json(files);
});

// --- globby ---
app.get("/globby-search", async (req, res) => {
  // ruleid: vygl.javascript.node-stdlib.glob-path-traversal
  const files = await globby(req.params.pattern);
  res.json(files);
});

// --- glob.stream ---
app.get("/stream", (req, res) => {
  // ruleid: vygl.javascript.node-stdlib.glob-path-traversal
  const stream = glob.stream(req.query.glob);
  res.json(stream);
});

// --- template literal with user input ---
app.get("/template", (req, res) => {
  // ruleid: vygl.javascript.node-stdlib.glob-path-traversal
  const files = fg.sync(`${BASE}/${req.query.subdir}/**/*.js`);
  res.json(files);
});

// --- safe: path.basename strips traversal ---
app.get("/safe-list", (req, res) => {
  const safe = path.basename(req.query.dir);
  // ok: vygl.javascript.node-stdlib.glob-path-traversal
  const files = glob.sync(path.join(BASE, safe, "/*.json"));
  res.json(files);
});

// --- safe: constant pattern ---
app.get("/safe-static", (req, res) => {
  // ok: vygl.javascript.node-stdlib.glob-path-traversal
  const files = fg.sync("/var/www/uploads/*.png");
  res.json(files);
});

// --- source-shaped access on a NON-request object, outside any handler ---
const settings = loadSettings();
// ok: vygl.javascript.node-stdlib.glob-path-traversal
const cfgFiles = glob.sync(BASE + "/" + settings.query.filter);

module.exports = app;
