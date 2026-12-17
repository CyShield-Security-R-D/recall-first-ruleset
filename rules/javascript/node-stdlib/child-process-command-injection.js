const http = require("http");
const cp = require("child_process");
const { exec, execSync, spawn, spawnSync, execFile, execFileSync, fork } = require("child_process");

// ---- always-shell sinks (exec / execSync) ----

http
  .createServer((req, res) => {
    const url = new URL(req.url, "http://localhost");
    const host = url.searchParams.get("host");

    // ruleid: vygl.javascript.node-stdlib.child-process-command-injection
    cp.exec("ping -c 1 " + host, (err, stdout) => res.end(stdout));
  })
  .listen(3000);

function handler(req, res) {
  const file = req.body.filename;

  // ruleid: vygl.javascript.node-stdlib.child-process-command-injection
  const out = execSync(`cat /var/data/${file}`);

  // ruleid: vygl.javascript.node-stdlib.child-process-command-injection
  spawn("sh", ["-c", "tar -czf out.tgz " + req.query.dir], { shell: true });

  res.end(out);
}

// ---- spawn/spawnSync/execFile/execFileSync with shell:true ----

function shellTrue(req, res) {
  // ruleid: vygl.javascript.node-stdlib.child-process-command-injection
  cp.spawnSync("ls " + req.query.path, [], { shell: true });

  // ruleid: vygl.javascript.node-stdlib.child-process-command-injection
  execFile("bash", ["-c", req.body.cmd], { shell: true });

  // ruleid: vygl.javascript.node-stdlib.child-process-command-injection
  execFileSync("bash", ["-c", req.params.cmd], { shell: true });

  res.end();
}

// ---- fork with tainted module path ----

function forkTainted(req, res) {
  // ruleid: vygl.javascript.node-stdlib.child-process-command-injection
  cp.fork(req.query.module, []);
}

// ---- CLI / process.argv source ----

function fromArgv() {
  const target = process.argv[2];
  // ruleid: vygl.javascript.node-stdlib.child-process-command-injection
  exec("nmap " + target);
}

// ---- process.env source ----

function fromEnv() {
  const host = process.env.TARGET_HOST;
  // ruleid: vygl.javascript.node-stdlib.child-process-command-injection
  execSync(`ssh ${host} uptime`);
}

// ---- headers source ----

function fromHeaders(req, res) {
  // ruleid: vygl.javascript.node-stdlib.child-process-command-injection
  execSync("git log --author=" + req.headers["x-author"]);
}

// ---- safe variants ----

function safeExecFile(req, res) {
  const file = req.body.filename;
  // ok: vygl.javascript.node-stdlib.child-process-command-injection
  const out = cp.execFile("cat", [file]);
  res.end(out);
}

function constantCommand(res) {
  // ok: vygl.javascript.node-stdlib.child-process-command-injection
  cp.exec("uptime", (err, stdout) => res.end(stdout));
}

function safeFork() {
  // ok: vygl.javascript.node-stdlib.child-process-command-injection
  cp.fork("./worker.js", []);
}

function safeNumeric(req, res) {
  // ok: vygl.javascript.node-stdlib.child-process-command-injection
  cp.exec("kill -9 " + parseInt(req.query.pid));
  res.end();
}

// ---- source-shaped access on a NON-request object, outside any handler ----
// The old unanchored rule flagged these; the handler-anchored rule must not.
const settings = loadSettings();
// ok: vygl.javascript.node-stdlib.child-process-command-injection
cp.exec("backup " + settings.query.target);

module.exports = { handler, safeExecFile, constantCommand };
