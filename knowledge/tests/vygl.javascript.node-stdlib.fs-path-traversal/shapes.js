// Semantic tests for vygl.javascript.node-stdlib.fs-path-traversal (spec revision 1).
// ruleid/ok: every engine; ruleid(<engine>)/ok(<engine>): one engine;
// todoruleid: documented false negative; todook: documented false positive.
const fs = require("fs");
const fsp = require("fs/promises");
const http = require("http");
const path = require("path");

const BASE = "/srv/app/data";

function read(req, res) {
  // ruleid: vygl.javascript.node-stdlib.fs-path-traversal
  res.end(fs.readFileSync(path.join(BASE, req.query.file)));
}

async function remove(req, res) {
  // ruleid: vygl.javascript.node-stdlib.fs-path-traversal
  await fsp.unlink(BASE + "/" + req.body.name);
  res.end("ok");
}

const server = http.createServer((req, res) => {
  const name = new URL(req.url, "http://localhost").searchParams.get("f");
  // todoruleid: vygl.javascript.node-stdlib.fs-path-traversal
  fs.createReadStream(path.join(BASE, name)).pipe(res);
});

function basenameOnly(req, res) {
  // ok: vygl.javascript.node-stdlib.fs-path-traversal
  res.end(fs.readFileSync(path.join(BASE, path.basename(req.query.file))));
}

function cliMain() {
  // todook: vygl.javascript.node-stdlib.fs-path-traversal
  return fs.readFileSync(process.argv[2], "utf8");
}

module.exports = { read, remove, server, basenameOnly, cliMain };
