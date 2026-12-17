const http = require("http");
const url = require("url");
const escapeHtml = require("escape-html");

http
  .createServer((req, res) => {
    res.setHeader("Content-Type", "text/html");
    const parsed = new URL(req.url, "http://localhost");
    const name = parsed.searchParams.get("name");
    const legacy = url.parse(req.url, true);

    if (parsed.pathname === "/hello") {
      // ruleid: vygl.javascript.node-stdlib.http-server-reflected-xss
      res.end("<h1>Hello " + name + "</h1>");
    } else if (parsed.pathname === "/echo") {
      // ruleid: vygl.javascript.node-stdlib.http-server-reflected-xss
      res.write(`<div>You requested ${req.url}</div>`);
      res.end();
    } else if (parsed.pathname === "/legacy") {
      // ruleid: vygl.javascript.node-stdlib.http-server-reflected-xss
      res.end("<p>" + legacy.query.q + "</p>");
    } else if (parsed.pathname === "/header") {
      // ruleid: vygl.javascript.node-stdlib.http-server-reflected-xss
      res.write("<div>" + req.headers.referer + "</div>");
      res.end();
    } else if (parsed.pathname === "/remoteip") {
      // ruleid: vygl.javascript.node-stdlib.http-server-reflected-xss
      res.write("<div>IP: " + req.socket.remoteAddress + "</div>");
      res.end();
    } else if (parsed.pathname === "/searchparams") {
      const params = new URLSearchParams(parsed.search);
      // ruleid: vygl.javascript.node-stdlib.http-server-reflected-xss
      res.end("<div>q=" + params.get("q") + "</div>");
    } else if (parsed.pathname === "/safe") {
      // ok: vygl.javascript.node-stdlib.http-server-reflected-xss
      res.end("<h1>Hello " + escapeHtml(name) + "</h1>");
    } else {
      // ok: vygl.javascript.node-stdlib.http-server-reflected-xss
      res.end("<h1>Not found</h1>");
    }
  })
  .listen(8080);

// --- source-shaped access on a NON-request object, outside any handler ---
const settings = loadSettings();
// ok: vygl.javascript.node-stdlib.http-server-reflected-xss
process.stdout.write("<div>" + settings.headers.referer + "</div>");

// --- precision audit ---
// A two-parameter collection callback is not an HTTP handler, even when its
// parameters have request/response-shaped members.
function vyglNotARequestHandler(records) {
  records.forEach((record, out) => {
    // ok: vygl.javascript.node-stdlib.http-server-reflected-xss
    out.write("<div>" + record.headers.referer + "</div>");
  });
}

// The response is declared as JSON / plain text before the body is written:
// a browser does not render it as markup.
http.createServer((req, res) => {
  const u = new URL(req.url, "http://localhost");
  if (u.pathname === "/json") {
    res.writeHead(200, { "Content-Type": "application/json" });
    // ok: vygl.javascript.node-stdlib.http-server-reflected-xss
    res.end(JSON.stringify({ q: u.searchParams.get("q") }));
    return;
  }
  if (u.pathname === "/text") {
    res.setHeader("Content-Type", "text/plain; charset=utf-8");
    // ok: vygl.javascript.node-stdlib.http-server-reflected-xss
    res.end("you asked for " + u.searchParams.get("q"));
    return;
  }
  // an explicit HTML (or SVG) type is still a sink
  res.writeHead(200, { "Content-Type": "text/html" });
  // ruleid: vygl.javascript.node-stdlib.http-server-reflected-xss
  res.end("<p>" + u.searchParams.get("q") + "</p>");
});

http.createServer((req, res) => {
  const u = new URL(req.url, "http://localhost");
  res.setHeader("Content-Type", "image/svg+xml");
  // ruleid: vygl.javascript.node-stdlib.http-server-reflected-xss
  res.end("<svg><text>" + u.searchParams.get("label") + "</text></svg>");
});

// Every XML-family media type is rendered as a document by browsers and can
// carry script (xhtml-namespaced <script>), so it is not a safe Content-Type.
http.createServer((req, res) => {
  const u = new URL(req.url, "http://localhost");
  res.writeHead(200, { "Content-Type": "application/rss+xml" });
  // ruleid: vygl.javascript.node-stdlib.http-server-reflected-xss
  res.end("<rss><title>" + u.searchParams.get("q") + "</title></rss>");
});

// A JSON default that is overridden with text/html before the write.
http.createServer((req, res) => {
  const u = new URL(req.url, "http://localhost");
  res.setHeader("Content-Type", "application/json");
  if (u.pathname === "/page") {
    res.setHeader("Content-Type", "text/html");
    // ruleid: vygl.javascript.node-stdlib.http-server-reflected-xss
    res.end("<p>" + u.searchParams.get("q") + "</p>");
    return;
  }
  // ok: vygl.javascript.node-stdlib.http-server-reflected-xss
  res.end(JSON.stringify({ q: u.searchParams.get("q") }));
});
