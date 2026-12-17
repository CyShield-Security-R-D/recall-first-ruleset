const express = require("express");
const escapeHtml = require("escape-html");
const app = express();

app.get("/hello", (req, res) => {
  res.set("Content-Type", "text/html");
  // ruleid: vygl.javascript.express.reflected-xss-res-send
  res.send("<h1>Hello " + req.query.name + "</h1>");
});

app.get("/greet", (req, res) => {
  // ruleid: vygl.javascript.express.reflected-xss-res-send
  res.write(`<div>${req.params.user}</div>`);
  res.end();
});

app.get("/end", (req, res) => {
  res.set("Content-Type", "text/html");
  // ruleid: vygl.javascript.express.reflected-xss-res-send
  res.end("<p>" + req.body.comment + "</p>");
});

app.get("/jsonp", (req, res) => {
  // ruleid: vygl.javascript.express.reflected-xss-res-send
  res.jsonp("<b>" + req.query.cb + "</b>");
});

app.get("/header", (req, res) => {
  res.set("Content-Type", "text/html");
  // ruleid: vygl.javascript.express.reflected-xss-res-send
  res.send("<div>" + req.headers["x-forwarded-host"] + "</div>");
});

app.get("/cookie", (req, res) => {
  res.set("Content-Type", "text/html");
  // ruleid: vygl.javascript.express.reflected-xss-res-send
  res.send(`<div>${req.cookies.theme}</div>`);
});

app.get("/render", (req, res) => {
  // ruleid: vygl.javascript.express.reflected-xss-res-send
  res.render("profile", { bio: req.query.bio });
});

app.get("/ip", (req, res) => {
  res.set("Content-Type", "text/html");
  // ruleid: vygl.javascript.express.reflected-xss-res-send
  res.send("<div>Your IP: " + req.ip + "</div>");
});

app.get("/url", (req, res) => {
  res.set("Content-Type", "text/html");
  // ruleid: vygl.javascript.express.reflected-xss-res-send
  res.send("<div>Path: " + req.url + "</div>");
});

app.get("/get-header", (req, res) => {
  res.set("Content-Type", "text/html");
  // ruleid: vygl.javascript.express.reflected-xss-res-send
  res.send("<div>Host: " + req.get("host") + "</div>");
});

app.get("/safe", (req, res) => {
  res.set("Content-Type", "text/html");
  // ok: vygl.javascript.express.reflected-xss-res-send
  res.send("<h1>Hello " + escapeHtml(req.query.name) + "</h1>");
});

app.get("/static", (req, res) => {
  // ok: vygl.javascript.express.reflected-xss-res-send
  res.send("<h1>Welcome</h1>");
});

app.get("/safe-uri", (req, res) => {
  res.set("Content-Type", "text/html");
  // ok: vygl.javascript.express.reflected-xss-res-send
  res.send("<a href='" + encodeURIComponent(req.query.url) + "'>link</a>");
});

// source-shaped access on a NON-request object, outside any handler:
// the old unanchored rule flagged this; the handler-anchored rule must not.
const cfg = loadConfig();
const resp = getResponse();
// ok: vygl.javascript.express.reflected-xss-res-send
resp.send("<div>" + cfg.query.name + "</div>");
