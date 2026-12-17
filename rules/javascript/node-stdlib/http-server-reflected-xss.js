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
