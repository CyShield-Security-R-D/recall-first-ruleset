// --- review pass 2: a Fastify plugin module never imports fastify; the inline route
// registration is the framework evidence, also when the handler says (req, res) ---
module.exports = async function reviewPlugin(fastify, opts) {
  fastify.get('/review-plugin', async (req, res) => {
    // ruleid: vygl.javascript.fastify.reply-reflected-xss
    res.type('text/html').send('<b>' + req.query.name + '</b>');
  });
};

// --- precision audit (framework gate) ---
// This block sits BEFORE the framework is required: CommonJS code that does not
// use fastify. The old gate alternative `require ...` matched any CommonJS file.
const gateProbeHost = require("./plugin-host");
gateProbeHost.mount(async (fastify, opts) => {
  // a two-parameter helper that is not registered as a route and does not use
  // the (request, reply) signature is not a Fastify handler
  const relay = async (request, out) => {
    // ok: vygl.javascript.fastify.reply-reflected-xss
    out.send(request.query.q);
  };
  return relay;
});
// --- end precision audit (framework gate) ---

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

// --- precision audit ---
// A two-parameter callback is not a Fastify handler: `comment.body` is a
// field of a domain object, not the HTTP request body.
function summarise(comments) {
  return comments.map((comment, index) => {
    // ok: vygl.javascript.fastify.reply-reflected-xss
    reply2.send(comment.body);
    return index;
  });
}

fastify.get("/plain", async (req, reply) => {
  // a non-HTML content type is not rendered by the browser
  // ok: vygl.javascript.fastify.reply-reflected-xss
  return reply.type("text/plain").send(req.query.q);
});
fastify.get("/csv", async (req, reply) => {
  reply.header("Content-Type", "text/csv");
  // ok: vygl.javascript.fastify.reply-reflected-xss
  return reply.send(req.query.q);
});

// --- review pass: types a browser still executes script in ---
fastify.get("/svg", async (req, reply) => {
  reply.type("image/svg+xml");
  // ruleid: vygl.javascript.fastify.reply-reflected-xss
  return reply.send("<svg xmlns='http://www.w3.org/2000/svg'>" + req.query.q + "</svg>");
});

// --- review pass 2: a hook can answer the request itself ---
fastify.addHook('preHandler', async (request, reply) => {
  // ruleid: vygl.javascript.fastify.reply-reflected-xss
  reply.type('text/html').send('<b>' + request.query.name + '</b>');
});

// --- review pass 3: shorthand route declaration, fastify.get(path, { schema, handler }),
// is an inline registration whatever the handler parameters are called ---
fastify.post("/review-shorthand", {
  schema: {},
  handler: async (q, r) => {
    // ruleid: vygl.javascript.fastify.reply-reflected-xss
    r.type('text/html').send('<b>' + q.query.name + '</b>');
  },
});

// the same key on an object that is not a route declaration is not a handler
const reviewQueueWorker = {
  handler: async (job, done) => {
    // ok: vygl.javascript.fastify.reply-reflected-xss
    done.type('text/html').send('<b>' + job.query.name + '</b>');
  },
};
