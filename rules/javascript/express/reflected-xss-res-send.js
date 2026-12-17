// --- review pass 2: an inline route registration is framework evidence even
// before/without an express import (route modules that receive `app`) ---
module.exports.mount = function (app) {
  app.post("/review-gate", requireLogin, (q, s) => {
    // ruleid: vygl.javascript.express.reflected-xss-res-send
    s.jsonp("<b>" + q.query.cb + "</b>");
  });
};

// --- precision audit (framework gate) ---
// This block sits BEFORE the framework is required: CommonJS code that does not
// use express. The old gate alternative `require ...` matched any CommonJS file.
const gateProbeDep = require("lodash");
function gateProbe(request, out) {
  // ok: vygl.javascript.express.reflected-xss-res-send
  out.send(request.query.q);
}
// --- end precision audit (framework gate) ---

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

// --- precision audit ---
// (item, out) is not (req, res)
function emit(item, out) {
  // ok: vygl.javascript.express.reflected-xss-res-send
  out.send(item.body);
}

app.post("/export", (req, res) => {
  // a non-HTML Content-Type is not rendered by the browser
  res.setHeader("Content-Type", "application/vnd.openxmlformats-officedocument.wordprocessingml.document");
  // ok: vygl.javascript.express.reflected-xss-res-send
  res.send(req.body.document);
});

app.get("/echo.json", (req, res) => {
  res.type("json");
  // ok: vygl.javascript.express.reflected-xss-res-send
  res.send(JSON.stringify(req.query));
});

app.get("/echo.html", (req, res) => {
  res.setHeader("Content-Type", "text/html; charset=utf-8");
  // ruleid: vygl.javascript.express.reflected-xss-res-send
  res.send("<p>" + req.query.q + "</p>");
});

// --- review pass: types a browser still executes script in ---
app.get("/echo.svg", (req, res) => {
  res.setHeader("Content-Type", "image/svg+xml");
  // ruleid: vygl.javascript.express.reflected-xss-res-send
  res.send("<svg xmlns='http://www.w3.org/2000/svg'>" + req.query.q + "</svg>");
});
app.get("/echo.htm", (req, res) => {
  res.type("htm");
  // ruleid: vygl.javascript.express.reflected-xss-res-send
  res.send("<p>" + req.query.q + "</p>");
});
app.get("/echo.xml", (req, res) => {
  res.type("application/xml");
  // ruleid: vygl.javascript.express.reflected-xss-res-send
  res.send("<doc>" + req.query.q + "</doc>");
});
// inline registration behind middleware, request parameter not called req
app.get("/echo-mw", requireLogin, (q, s) => {
  // ruleid: vygl.javascript.express.reflected-xss-res-send
  s.send("<p>" + q.query.q + "</p>");
});

// --- review pass 2: router.route(path).verb(handler) with unconventional parameter names ---
router.route("/review-chain").get(listAll).post((q, s) => {
  // ruleid: vygl.javascript.express.reflected-xss-res-send
  s.jsonp("<b>" + q.query.cb + "</b>");
});

// --- review pass 3: inline handler passed through a wrapper, parameters not called req/res ---
router.get('/review-wrapped', requireLogin, catchAsync((q, s) => {
  // ruleid: vygl.javascript.express.reflected-xss-res-send
  s.jsonp("<b>" + q.query.cb + "</b>");
}));
// a wrapped callback outside a route registration is not a request handler
queue.process('review-job', catchAsync((job, done) => {
  // ok: vygl.javascript.express.reflected-xss-res-send
  done.jsonp("<b>" + job.query.cb + "</b>");
}));
