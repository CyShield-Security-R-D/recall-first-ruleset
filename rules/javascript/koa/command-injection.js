const Koa = require("koa");
const Router = require("@koa/router");
const cp = require("child_process");
const { exec, execSync, spawn, spawnSync, execFile, execFileSync, fork } = require("child_process");
const shellQuote = require("shell-quote");

const app = new Koa();
const router = new Router();

// ---- ok: ctx-shaped access on a NON-ctx object at top level (old unanchored rule would flag) ----
const cfg = loadConfig();
// ok: vygl.javascript.koa.command-injection
exec("ping " + cfg.query.host);

// ---- always-shell sinks ----

module.exports = async (ctx) => {
  // ruleid: vygl.javascript.koa.command-injection
  exec("ping " + ctx.query.host);

  const f = ctx.request.body.file;
  // ruleid: vygl.javascript.koa.command-injection
  require("child_process").execSync(`cat ${f}`);

  // ---- spawn with shell:true ----

  // ruleid: vygl.javascript.koa.command-injection
  spawn("bash", ["-c", ctx.params.cmd], { shell: true });

  // ruleid: vygl.javascript.koa.command-injection
  spawnSync("ls " + ctx.query.dir, [], { shell: true });

  // ---- execFile/execFileSync with shell:true ----

  // ruleid: vygl.javascript.koa.command-injection
  execFile("sh", ["-c", ctx.request.body.script], { shell: true });

  // ruleid: vygl.javascript.koa.command-injection
  execFileSync("bash", ["-c", ctx.headers["x-cmd"]], { shell: true });

  // ---- fork with tainted module path ----

  // ruleid: vygl.javascript.koa.command-injection
  cp.fork(ctx.query.module, []);

  // ---- cookies source ----

  // ruleid: vygl.javascript.koa.command-injection
  exec("id " + ctx.cookies.get("user"));

  // ---- safe variants ----

  // ok: vygl.javascript.koa.command-injection
  execFile("ping", [ctx.query.host]);

  // ok: vygl.javascript.koa.command-injection
  cp.exec("uptime");

  // ---- sanitized flows ----

  // ok: vygl.javascript.koa.command-injection
  exec("kill " + Number(ctx.query.pid));

  // ok: vygl.javascript.koa.command-injection
  execSync("kill " + parseInt(ctx.query.pid, 10));

  // ok: vygl.javascript.koa.command-injection
  exec("cat " + shellQuote.quote([ctx.request.body.file]));
};

// --- precision audit ---
// A one- or two-parameter callback is not a Koa middleware: `s.query` /
// `item.params` are fields of domain objects, not of the Koa context.
function replay(savedSearches) {
  savedSearches.forEach((s) => {
    // ok: vygl.javascript.koa.command-injection
    cp.exec("grep " + s.query.text);
  });
  return savedSearches.map((item, next) => {
    // ok: vygl.javascript.koa.command-injection
    cp.exec("grep " + item.params.id);
    return next;
  });
}

router.get("/slug", async (ctx) => {
  // RegExp.prototype.exec is not child_process.exec
  // ok: vygl.javascript.koa.command-injection
  const m = /^[a-z-]+$/.exec(ctx.query.slug);
  // ok: vygl.javascript.koa.command-injection
  const n = SLUG_RE.exec(ctx.query.slug);
  ctx.body = [m, n];
});

router.get("/tool", async (ctx) => {
  // a camelCase regex name is still a regex ...
  // ok: vygl.javascript.koa.command-injection
  const m = slugRe.exec(ctx.query.slug);
  // ... but a receiver that merely ends in "re" is not
  // ruleid: vygl.javascript.koa.command-injection
  core.exec("convert " + ctx.query.file);
  // ruleid: vygl.javascript.koa.command-injection
  this.store.exec("backup " + ctx.query.name);
  ctx.body = m;
});

// --- review pass: inline registration behind middleware, request parameter not conventionally named ---
router.get("/mw-ping", requireLogin, async (c) => {
  // ruleid: vygl.javascript.koa.command-injection
  exec("ping " + c.query.host);
});

// --- AWS-Lambda-style handler: `(event, context)` receives the HTTP request as `event` ---
exports.lambdaHandler = async (event, context) => {
  // ruleid: vygl.javascript.koa.command-injection
  exec("ping " + event.headers['x-ping-host']);
};

// an `(event, index)` collection callback of the same shape is not a handler
auditEvents.forEach(async (event, index) => {
  // ok: vygl.javascript.koa.command-injection
  exec("ping " + event.headers['x-ping-host']);
});
