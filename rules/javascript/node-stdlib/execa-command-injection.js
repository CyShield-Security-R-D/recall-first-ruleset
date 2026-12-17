const express = require("express");
const { execa, execaSync, execaCommand, execaCommandSync } = require("execa");

const app = express();

// ---- execa.command / execaCommand — always shell-parses the string ----

app.get("/run", async (req, res) => {
  // ruleid: vygl.javascript.node-stdlib.execa-command-injection
  const result = await execaCommand("ls " + req.query.path);
  res.end(result.stdout);
});

app.post("/build", async (req, res) => {
  // ruleid: vygl.javascript.node-stdlib.execa-command-injection
  await execaCommand(`make ${req.body.target}`);
  res.end();
});

app.post("/build-sync", (req, res) => {
  // ruleid: vygl.javascript.node-stdlib.execa-command-injection
  execaCommandSync("make " + req.body.target);
  res.end();
});

// ---- execa with shell:true ----

app.post("/convert", async (req, res) => {
  // ruleid: vygl.javascript.node-stdlib.execa-command-injection
  await execa("bash", ["-c", req.body.cmd], { shell: true });
  res.end();
});

app.post("/compress", async (req, res) => {
  const dir = req.params.dir;
  // ruleid: vygl.javascript.node-stdlib.execa-command-injection
  await execa("tar", ["-czf", "/tmp/out.tgz", dir], { shell: true });
  res.end();
});

// ---- execaSync with shell:true ----

app.get("/stat", (req, res) => {
  // ruleid: vygl.javascript.node-stdlib.execa-command-injection
  execaSync("stat", [req.query.file], { shell: true });
  res.end();
});

// ---- CLI / env source ----

async function fromArgv() {
  const target = process.argv[2];
  // ruleid: vygl.javascript.node-stdlib.execa-command-injection
  await execaCommand("nmap " + target);
}

// ---- safe variants ----

app.get("/safe-ping", async (req, res) => {
  // ok: vygl.javascript.node-stdlib.execa-command-injection
  const r = await execa("ping", ["-c", "1", req.query.host]);
  res.end(r.stdout);
});

app.get("/safe-static", async (req, res) => {
  // ok: vygl.javascript.node-stdlib.execa-command-injection
  const r = await execaCommand("uptime");
  res.end(r.stdout);
});

app.get("/safe-numeric", async (req, res) => {
  // ok: vygl.javascript.node-stdlib.execa-command-injection
  await execaCommand("tail -n " + parseInt(req.query.n) + " app.log");
  res.end();
});

// ---- source-shaped access on a NON-request object, outside any handler ----
const settings = loadSettings();
// ok: vygl.javascript.node-stdlib.execa-command-injection
execaCommand("backup " + settings.query.target);

module.exports = app;
