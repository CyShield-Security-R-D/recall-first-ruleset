const fastify = require("fastify")();
const escapeHtml = require("escape-html");

fastify.get("/hello", async (req, reply) => {
  const name = req.query.name;
  // ruleid: vygl.javascript.fastify.reply-reflected-xss
  reply.type("text/html").send("<h1>Hello " + name + "</h1>");
});

fastify.get("/profile", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.reply-reflected-xss
  reply.send(`<div>Welcome ${req.query.user}</div>`);
});

fastify.get("/page", async (req, reply) => {
  const bio = req.body.bio;
  // ruleid: vygl.javascript.fastify.reply-reflected-xss
  reply.header("content-type", "text/html").send("<p>" + bio + "</p>");
});

fastify.get("/header", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.reply-reflected-xss
  reply.send("<div>" + req.headers["x-forwarded-host"] + "</div>");
});

fastify.get("/raw", async (req, reply) => {
  reply.raw.setHeader("Content-Type", "text/html");
  // ruleid: vygl.javascript.fastify.reply-reflected-xss
  reply.raw.write(`<p>${req.params.id}</p>`);
  reply.raw.end();
});

fastify.get("/view", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.reply-reflected-xss
  reply.view("profile.ejs", { bio: req.query.bio });
});

fastify.get("/url", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.reply-reflected-xss
  reply.type("text/html").send("<div>URL: " + req.url + "</div>");
});

fastify.get("/rawurl", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.reply-reflected-xss
  reply.send("<div>" + req.raw.url + "</div>");
});

fastify.get("/ip", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.reply-reflected-xss
  reply.type("text/html").send("<div>IP: " + req.ip + "</div>");
});

fastify.get("/json", async (req, reply) => {
  // ok: vygl.javascript.fastify.reply-reflected-xss
  reply.send({ name: req.query.name });
});

fastify.get("/escaped", async (req, reply) => {
  // ok: vygl.javascript.fastify.reply-reflected-xss
  reply.type("text/html").send("<h1>Hello " + escapeHtml(req.query.name) + "</h1>");
});

fastify.get("/static-html", async (req, reply) => {
  // ok: vygl.javascript.fastify.reply-reflected-xss
  reply.type("text/html").send("<h1>Welcome</h1>");
});

const he = require("he");
const validator = require("validator");

fastify.get("/he", async (req, reply) => {
  // ok: vygl.javascript.fastify.reply-reflected-xss
  reply.type("text/html").send("<h1>Hello " + he.encode(req.query.name) + "</h1>");
});

fastify.get("/validator", async (req, reply) => {
  // ok: vygl.javascript.fastify.reply-reflected-xss
  reply.type("text/html").send("<h1>Hello " + validator.escape(req.query.name) + "</h1>");
});

fastify.get("/uri", async (req, reply) => {
  // ok: vygl.javascript.fastify.reply-reflected-xss
  reply.type("text/html").send("<a href='" + encodeURIComponent(req.query.next) + "'>go</a>");
});

// Not a Fastify request object, and outside any handler: must NOT be flagged.
const cfg = loadConfig();
const resp = getReply();
// ok: vygl.javascript.fastify.reply-reflected-xss
resp.send("<div>" + cfg.query.name + "</div>");

module.exports = fastify;
