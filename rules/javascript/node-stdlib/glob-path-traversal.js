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

// Arity alone does not make a callback an HTTP handler: the first parameter of
// this collection callback merely has request-shaped property names.
function vyglNotARequestHandler(records) {
  records.forEach(async (record, index) => {
    // ok: vygl.javascript.node-stdlib.glob-path-traversal
    const files = glob.sync(BASE + "/" + record.query.filter);
  });
}

// --- precision audit: argument focus and containment guards ---
app.get("/audit-opts", (req, res) => {
  // request data only selects a non-path option
  // ok: vygl.javascript.node-stdlib.glob-path-traversal
  const files = glob.sync(path.join(BASE, "*.md"), { nocase: req.query.nocase === "1" });
  res.json(files);
});

app.get("/audit-cwd", (req, res) => {
  // ruleid: vygl.javascript.node-stdlib.glob-path-traversal
  const files = glob.sync("*.md", { cwd: req.query.dir });
  res.json(files);
});

app.get("/audit-guarded", (req, res) => {
  const dir = path.resolve(BASE, req.query.dir);
  if (!dir.startsWith(BASE + path.sep)) {
    return res.status(403).end();
  }
  // ok: vygl.javascript.node-stdlib.glob-path-traversal
  res.json(glob.sync(path.join(dir, "*.md")));
});

app.get("/audit-logged-only", (req, res) => {
  const dir = path.resolve(BASE, req.query.dir);
  if (!dir.startsWith(BASE + path.sep)) {
    console.warn("outside base");
  }
  // ruleid: vygl.javascript.node-stdlib.glob-path-traversal
  res.json(glob.sync(path.join(dir, "*.md")));
});

app.get("/audit-prefix-unnormalised", (req, res) => {
  const dir = req.query.dir;
  // a prefix test on a value that was never normalised: "docs/../../etc" passes
  if (!dir.startsWith("docs/")) return res.status(400).end();
  // ruleid: vygl.javascript.node-stdlib.glob-path-traversal
  res.json(glob.sync(path.join(BASE, dir, "*.md")));
});

app.get("/audit-allowlist", (req, res) => {
  const dir = req.query.dir;
  if (!/^[a-z0-9_-]+$/.test(dir)) return res.status(400).end();
  // ok: vygl.javascript.node-stdlib.glob-path-traversal
  res.json(glob.sync(path.join(BASE, dir, "*.md")));
});

// --- adversarial review: a dot-dot test does not stop an absolute path ---
app.get("/review-dotdot-resolve", (req, res) => {
  const dir = req.query.dir;
  if (dir.includes("..")) return res.status(400).end();
  // ruleid: vygl.javascript.node-stdlib.glob-path-traversal
  res.json(glob.sync(path.resolve(BASE, dir) + "/*.md"));
});

app.get("/review-dotdot-join", (req, res) => {
  const dir = req.query.dir;
  if (dir.includes("..")) return res.status(400).end();
  // ok: vygl.javascript.node-stdlib.glob-path-traversal
  res.json(glob.sync(path.join(BASE, dir, "*.md")));
});

app.get("/review-conjunction", (req, res) => {
  const dir = path.resolve(BASE, req.query.dir);
  if (!dir.startsWith(BASE + path.sep) && !req.query.all) return res.status(403).end();
  // ruleid: vygl.javascript.node-stdlib.glob-path-traversal
  res.json(glob.sync(path.join(dir, "*.md")));
});

// AWS-Lambda-style handler: the request arrives as `event`, next to `context`.
exports.vyglLambdaHandler = async (event, context) => {
  const { filter } = JSON.parse(event.body);
  // ruleid: vygl.javascript.node-stdlib.glob-path-traversal
  const files = glob.sync(BASE + "/" + filter);
  return { statusCode: 200, body: JSON.stringify(files) };
};

// A collection callback over records that are merely called `event` is not a handler.
function vyglNotALambdaHandler(calendarEvents) {
  calendarEvents.forEach(async (event, index) => {
    // ok: vygl.javascript.node-stdlib.glob-path-traversal
    const files = glob.sync(BASE + "/" + event.body.filter);
  });
}
