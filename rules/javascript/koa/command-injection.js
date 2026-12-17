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
