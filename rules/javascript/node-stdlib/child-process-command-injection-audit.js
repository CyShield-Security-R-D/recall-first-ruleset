// Hand-written fixture (ingest/audit_fixtures/, verified and copied by
// ingest/gen_audit_tier.py). The first part is the fixture the generator derived from
// child-process-command-injection.js, unchanged; the blocks marked "alias chain" add
// child_process reached through a binding established in this file, with look-alike
// twins. Edit this file, not the copy beside the rule.

// --- alias chain: look-alikes. Nothing here is bound to child_process; this block
// sits before the module is loaded, i.e. it behaves like a file that never loads it.
var vyglOther = { child: require("./child"), db: require("better-sqlite3") };
const vyglDbRun = vyglOther.db.exec;
function vyglFreeReceivers(x, sql, regex, db, stmt, pool) {
  // ok: vygl.javascript.node-stdlib.child-process-command-injection-audit
  regex.exec(x);
  // ok: vygl.javascript.node-stdlib.child-process-command-injection-audit
  db.exec(sql);
  // ok: vygl.javascript.node-stdlib.child-process-command-injection-audit
  stmt.exec(x);
  // ok: vygl.javascript.node-stdlib.child-process-command-injection-audit
  pool.exec(x);
  // ok: vygl.javascript.node-stdlib.child-process-command-injection-audit
  vyglOther.db.exec(sql);
  // ok: vygl.javascript.node-stdlib.child-process-command-injection-audit
  vyglOther.child.exec(sql);
  // ok: vygl.javascript.node-stdlib.child-process-command-injection-audit
  vyglDbRun(sql);
}
class VyglStore {
  constructor(db) {
    this.cp = require("./db");
    this.db = db;
  }
  find(sql) {
    // ok: vygl.javascript.node-stdlib.child-process-command-injection-audit
    return this.cp.exec(sql);
  }
}

const { execSync } = require("../lib/shell");
const http = require("http");
const cp = require("child_process");
const { exec, execSync, spawn, spawnSync, execFile, execFileSync, fork } = require("child_process");
const settings = loadSettings();

async function bad1(res, req) {
  // ruleid: vygl.javascript.node-stdlib.child-process-command-injection-audit
  res.end(execSync("du -sh " + req.query.dir));
}

async function bad2(host, res) {
  // ruleid: vygl.javascript.node-stdlib.child-process-command-injection-audit
  cp.exec("ping -c 1 " + host, (err, stdout) => res.end(stdout));
}

async function good1(res) {
  // ok: vygl.javascript.node-stdlib.child-process-command-injection-audit
  res.end(execSync("du -sh /var/tmp"));
}

async function good2(file) {
  // ok: vygl.javascript.node-stdlib.child-process-command-injection-audit
  const out = cp.execFile("cat", [file]);
}

// an iteration-callback parameter is an element of a value already in scope,
// not a value handed in by an unseen caller
async function iteration() {
  loadItems().forEach(async (res, req) => {
    // ok: vygl.javascript.node-stdlib.child-process-command-injection-audit
    res.end(execSync("du -sh " + req.query.dir));
  });
}

// ...unless the collection itself is a parameter (here iterated by a helper library)
async function iterationOverParameter(vyglItems) {
  vyglIter.forEach(vyglItems, async (res, req) => {
    // ruleid: vygl.javascript.node-stdlib.child-process-command-injection-audit
    res.end(execSync("du -sh " + req.query.dir));
  });
}

// --- alias chain: the module is held in an object property and called through it
var VyglNode = { child: require("child_process"), fs: require("fs"), db: require("./db") };
function vyglObjectProperty(paths, options, cb) {
  var command = "lsof -F n -- " + paths.join(" ");
  // ruleid: vygl.javascript.node-stdlib.child-process-command-injection-audit
  VyglNode.child.exec(command, options, cb);
}
function vyglObjectPropertyShell(dir) {
  // ruleid: vygl.javascript.node-stdlib.child-process-command-injection-audit
  VyglNode.child.spawnSync("ls " + dir, [], { shell: true });
}
function vyglObjectPropertyTwins(sql, file, options) {
  // ok: vygl.javascript.node-stdlib.child-process-command-injection-audit
  VyglNode.db.exec(sql);
  // ok: vygl.javascript.node-stdlib.child-process-command-injection-audit
  VyglNode.child.exec("lsof -F n", options);
  // ok: vygl.javascript.node-stdlib.child-process-command-injection-audit
  VyglNode.child.execFile("cat", [file]);
}

// --- alias chain: assigned to `this` in the constructor, called in a method
class VyglRunner {
  constructor(db) {
    this.cp = require("node:child_process");
    this.db = db;
  }
  show(rev) {
    // ruleid: vygl.javascript.node-stdlib.child-process-command-injection-audit
    return this.cp.execSync("git show " + rev);
  }
  find(sql) {
    // ok: vygl.javascript.node-stdlib.child-process-command-injection-audit
    return this.db.exec(sql);
  }
}
function VyglLegacy() {
  this.proc = require("child_process");
}
VyglLegacy.prototype.list = function (dir) {
  // ruleid: vygl.javascript.node-stdlib.child-process-command-injection-audit
  this.proc.exec("ls " + dir);
};

// --- alias chain: exec / execSync under another name
const vyglRun = cp.exec;
const { exec: vyglSh, execFile: vyglExecFile } = require("child_process");
const { execSync: vyglShSync } = cp;
const vyglExecAsync = require("util").promisify(cp.exec);
const vyglExecP = promisify(exec);
const vyglQuery = VyglNode.db.exec;
const vyglQueryP = promisify(VyglNode.db.exec);
async function vyglAliases(branch) {
  // ruleid: vygl.javascript.node-stdlib.child-process-command-injection-audit
  vyglRun("git checkout " + branch);
  // ruleid: vygl.javascript.node-stdlib.child-process-command-injection-audit
  vyglSh("git checkout " + branch);
  // ruleid: vygl.javascript.node-stdlib.child-process-command-injection-audit
  vyglShSync("git checkout " + branch);
  // ruleid: vygl.javascript.node-stdlib.child-process-command-injection-audit
  await vyglExecAsync("git checkout " + branch);
  // ruleid: vygl.javascript.node-stdlib.child-process-command-injection-audit
  await vyglExecP("git checkout " + branch);
}
async function vyglAliasTwins(branch, sql, options) {
  // ok: vygl.javascript.node-stdlib.child-process-command-injection-audit
  vyglRun("git status", options);
  // ok: vygl.javascript.node-stdlib.child-process-command-injection-audit
  vyglExecFile("git", ["checkout", branch]);
  // ok: vygl.javascript.node-stdlib.child-process-command-injection-audit
  vyglQuery(sql);
  // ok: vygl.javascript.node-stdlib.child-process-command-injection-audit
  await vyglQueryP(sql);
}
