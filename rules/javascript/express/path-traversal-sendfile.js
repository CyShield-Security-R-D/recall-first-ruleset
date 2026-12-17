// --- review pass 2: an inline route registration is framework evidence even
// before/without an express import (route modules that receive `app`) ---
module.exports.mount = function (app) {
  app.post("/review-gate", requireLogin, (q, s) => {
    // ruleid: vygl.javascript.express.path-traversal-sendfile
    s.sendFile(path.join(BASE, q.params.name));
  });
};

// --- precision audit (framework gate) ---
// This block sits BEFORE the framework is required: CommonJS code that does not
// use express. The old gate alternative `require ...` matched any CommonJS file.
const gateProbeDep = require("lodash");
function gateProbe(request, out) {
  // ok: vygl.javascript.express.path-traversal-sendfile
  gateProbeDep.noop(fs.readFileSync(request.params.name));
}
// --- end precision audit (framework gate) ---

const express = require("express");
const path = require("path");
const fs = require("fs");
const app = express();

const BASE = "/var/www/files";

// --- sendFile / download sinks ---
app.get("/file/:name", (req, res) => {
  // ruleid: vygl.javascript.express.path-traversal-sendfile
  res.sendFile(path.join(BASE, req.params.name));
});

app.get("/dl/:name", (req, res) => {
  // ruleid: vygl.javascript.express.path-traversal-sendfile
  res.download(path.join(BASE, req.params.name));
});

// --- res.render with tainted view name ---
app.get("/view", (req, res) => {
  // ruleid: vygl.javascript.express.path-traversal-sendfile
  res.render(req.query.template);
});

// --- fs read sinks ---
app.get("/read", (req, res) => {
  // ruleid: vygl.javascript.express.path-traversal-sendfile
  fs.readFile(req.query.path, "utf8", (e, data) => res.send(data));
});

app.get("/readSync/:doc", (req, res) => {
  // ruleid: vygl.javascript.express.path-traversal-sendfile
  const data = fs.readFileSync(BASE + "/" + req.params.doc);
  res.end(data);
});

app.get("/stream", (req, res) => {
  // ruleid: vygl.javascript.express.path-traversal-sendfile
  fs.createReadStream(path.join(BASE, req.query.file)).pipe(res);
});

// --- fs write sinks ---
app.post("/write", (req, res) => {
  // ruleid: vygl.javascript.express.path-traversal-sendfile
  fs.writeFile(req.body.target, req.body.content, () => res.end("saved"));
});

app.post("/append", (req, res) => {
  // ruleid: vygl.javascript.express.path-traversal-sendfile
  fs.appendFileSync(path.join(BASE, req.body.filename), req.body.data);
  res.end("appended");
});

// --- fs metadata/delete sinks ---
app.delete("/remove", (req, res) => {
  // ruleid: vygl.javascript.express.path-traversal-sendfile
  fs.unlink(path.join(BASE, req.query.file), () => res.end("deleted"));
});

app.get("/stat", (req, res) => {
  // ruleid: vygl.javascript.express.path-traversal-sendfile
  fs.stat(path.join(BASE, req.query.file), (err, st) => res.json(st));
});

app.get("/mkdir", (req, res) => {
  // ruleid: vygl.javascript.express.path-traversal-sendfile
  fs.mkdirSync(path.join(BASE, req.body.dir), { recursive: true });
  res.end("created");
});

// --- fs.promises sinks ---
app.get("/pread", async (req, res) => {
  // ruleid: vygl.javascript.express.path-traversal-sendfile
  const data = await fs.promises.readFile(path.join(BASE, req.query.file));
  res.end(data);
});

app.delete("/prm", async (req, res) => {
  // ruleid: vygl.javascript.express.path-traversal-sendfile
  await fs.promises.rm(path.join(BASE, req.body.target), { recursive: true });
  res.end("removed");
});

// --- from headers ---
app.get("/from-header", (req, res) => {
  // ruleid: vygl.javascript.express.path-traversal-sendfile
  fs.readFile(path.join(BASE, req.headers["x-file-name"]), (e, d) => res.end(d));
});

// --- safe variants ---
app.get("/safe/:name", (req, res) => {
  const name = path.basename(req.params.name);
  // ok: vygl.javascript.express.path-traversal-sendfile
  res.sendFile(name, { root: BASE });
});

app.get("/safe-static", (req, res) => {
  // ok: vygl.javascript.express.path-traversal-sendfile
  res.sendFile(path.join(BASE, "index.html"));
});

app.get("/safe-render", (req, res) => {
  // ok: vygl.javascript.express.path-traversal-sendfile
  res.render("dashboard");
});

app.get("/safe-sanitize/:name", (req, res) => {
  // ok: vygl.javascript.express.path-traversal-sendfile
  res.sendFile(sanitize(req.params.name), { root: BASE });
});

app.get("/safe-num", (req, res) => {
  // ok: vygl.javascript.express.path-traversal-sendfile
  fs.readFileSync(BASE + "/" + Number(req.query.id) + ".dat");
  res.end();
});

app.get("/safe-parseint", (req, res) => {
  // ok: vygl.javascript.express.path-traversal-sendfile
  fs.readFileSync(BASE + "/" + parseInt(req.query.id) + ".log");
  res.end();
});

// source-shaped access on a NON-request object, outside any handler:
// the old unanchored rule flagged this; the handler-anchored rule must not.
const cfg = loadConfig();
// ok: vygl.javascript.express.path-traversal-sendfile
fs.readFile(cfg.query.path, "utf8", () => {});

module.exports = app;

// --- precision audit ---
// A two-parameter callback is not an Express handler: `comment.body` is a
// field of a domain object, not the HTTP request body.
function summarise(comments) {
  return comments.map((comment, index) => {
    // ok: vygl.javascript.express.path-traversal-sendfile
    fs.readFileSync(comment.body);
    return index;
  });
}

app.post("/save", (req, res) => {
  // tainted DATA written to a fixed path is not path traversal
  // ok: vygl.javascript.express.path-traversal-sendfile
  fs.writeFile(path.join(BASE, "last-request.json"), JSON.stringify(req.body), () => res.end());
});

app.get("/guarded/:name", (req, res) => {
  const full = path.resolve(BASE, req.params.name);
  if (!full.startsWith(BASE + path.sep)) {
    return res.status(403).end();
  }
  // ok: vygl.javascript.express.path-traversal-sendfile
  res.sendFile(full);
});

app.get("/guarded2/:name", (req, res) => {
  const name = req.params.name;
  if (name.includes("..")) return res.status(400).end();
  // ok: vygl.javascript.express.path-traversal-sendfile
  fs.createReadStream(path.join(BASE, name)).pipe(res);
});

app.get("/rooted/:name", (req, res) => {
  // express resolves under `root` and rejects dot-dot segments
  // ok: vygl.javascript.express.path-traversal-sendfile
  res.sendFile(req.params.name, { root: BASE });
});

app.get("/logged-only/:name", (req, res) => {
  const full = path.resolve(BASE, req.params.name);
  if (!full.startsWith(BASE)) {
    console.warn("outside base");
  }
  // ruleid: vygl.javascript.express.path-traversal-sendfile
  res.sendFile(full);
});

app.get("/ext-only/:name", (req, res) => {
  const name = req.params.name;
  // an extension check is not an allow-list: "../../secret.txt" passes
  if (!/\.txt$/.test(name)) return res.status(400).end();
  // ruleid: vygl.javascript.express.path-traversal-sendfile
  res.sendFile(path.join(BASE, name));
});

app.get("/allow-listed/:name", (req, res) => {
  const name = req.params.name;
  if (!/^[\w-]+\.txt$/.test(name)) return res.status(400).end();
  // ok: vygl.javascript.express.path-traversal-sendfile
  res.sendFile(path.join(BASE, name));
});

app.post("/copy", (req, res) => {
  // ruleid: vygl.javascript.express.path-traversal-sendfile
  fs.copyFile(path.join(BASE, "template.txt"), path.join(BASE, req.body.dest), () => res.end());
});

// a project helper named for the containment it performs is trusted; one
// whose name says it is NOT safe (unsafe*, insecure*) is not
app.get("/helper/:name", (req, res) => {
  // ok: vygl.javascript.express.path-traversal-sendfile
  res.sendFile(safeJoin(BASE, req.params.name));
});
app.get("/helper-unsafe/:name", (req, res) => {
  // ruleid: vygl.javascript.express.path-traversal-sendfile
  res.sendFile(buildUnsafePath(BASE, req.params.name));
});

// --- review pass: guards that do not contain, and handlers behind middleware ---
app.get("/raw-prefix/:name", (req, res) => {
  const name = req.params.name;
  // a prefix check on the raw request value is not containment:
  // "report_/../../etc/passwd" passes it
  if (!name.startsWith("report_")) return res.status(400).end();
  // ruleid: vygl.javascript.express.path-traversal-sendfile
  res.sendFile(path.join(BASE, name));
});

app.get("/joined-then-checked/:name", (req, res) => {
  const full = path.join(BASE, req.params.name);
  if (full.indexOf(BASE) !== 0) {
    return res.status(403).end();
  }
  // ok: vygl.javascript.express.path-traversal-sendfile
  res.sendFile(full);
});

app.get("/match-anything/:name", (req, res) => {
  const name = req.params.name;
  // anchored, but `.+` validates nothing
  if (!/^.+$/.test(name)) return res.status(400).end();
  // ruleid: vygl.javascript.express.path-traversal-sendfile
  res.sendFile(path.join(BASE, name));
});

// inline registration behind middleware, request parameter not called req
app.get("/behind-middleware/:name", requireLogin, (q, s) => {
  // ruleid: vygl.javascript.express.path-traversal-sendfile
  s.sendFile(path.join(BASE, q.params.name));
});

// --- review pass 2: router.route(path).verb(handler) with unconventional parameter names ---
router.route("/review-chain").get(listAll).post((q, s) => {
  // ruleid: vygl.javascript.express.path-traversal-sendfile
  s.sendFile(path.join(BASE, q.params.name));
});

// --- review pass 2: a dot-dot check does not stop an absolute path; it is a guard only
// where the value is then appended under a base with path.join ---
app.get("/dotdot-then-direct", (req, res) => {
  const name = req.query.name;
  if (name.includes("..")) return res.status(400).end();
  // "/etc/passwd" contains no dot-dot
  // ruleid: vygl.javascript.express.path-traversal-sendfile
  res.sendFile(name);
});
app.get("/dotdot-then-resolve", (req, res) => {
  const name = req.query.name;
  if (name.includes("..")) return res.status(400).end();
  // path.resolve lets an absolute segment replace the base
  // ruleid: vygl.javascript.express.path-traversal-sendfile
  fs.readFile(path.resolve(BASE, name), (e, d) => res.end(d));
});
app.get("/dotdot-inverted", (req, res) => {
  const name = req.query.name;
  // leaves on the CLEAN value: what continues is the one with dot-dot
  if (name.indexOf("..") === -1) return res.status(204).end();
  // ruleid: vygl.javascript.express.path-traversal-sendfile
  res.sendFile(path.join(BASE, name));
});
app.get("/dotdot-indexof-then-join", (req, res) => {
  const name = req.query.name;
  if (name.indexOf("..") !== -1) return res.status(400).end();
  // ok: vygl.javascript.express.path-traversal-sendfile
  res.sendFile(path.join(BASE, name));
});
app.get("/backslash-class", (req, res) => {
  const name = req.query.name;
  // a class that admits a backslash is not an allow-list on Windows
  if (!/^[\w.\\]+$/.test(name)) return res.status(400).end();
  // ruleid: vygl.javascript.express.path-traversal-sendfile
  res.sendFile(path.join(BASE, name));
});
app.get("/helper-not-a-guard", (req, res) => {
  // "contain" in a name does not say the helper contains the path
  // ruleid: vygl.javascript.express.path-traversal-sendfile
  res.sendFile(path.join(BASE, containerFileName(req.query.name)));
});

// --- review pass 3: a prefix check against a bare separator holds for every absolute
// path, so it contains nothing (safe twin: the `guarded` case above, checked against the base directory) ---
app.get("/trivial-prefix/:name", (req, res) => {
  const full = path.normalize(req.params.name);
  if (!full.startsWith("/")) return res.status(400).end();
  // ruleid: vygl.javascript.express.path-traversal-sendfile
  res.sendFile(full);
});

// --- review pass 3: inline handler passed through a wrapper, parameters not called req/res ---
router.get('/review-wrapped', requireLogin, catchAsync((q, s) => {
  // ruleid: vygl.javascript.express.path-traversal-sendfile
  s.sendFile(path.join(BASE, q.params.name));
}));
// a wrapped callback outside a route registration is not a request handler
queue.process('review-job', catchAsync((job, done) => {
  // ok: vygl.javascript.express.path-traversal-sendfile
  done.sendFile(path.join(BASE, job.params.name));
}));

// --- AWS-Lambda-style handler: `(event, context)` receives the HTTP request as `event` ---
exports.lambdaHandler = async (event, context) => {
  const payload = JSON.parse(event.body);
  // ruleid: vygl.javascript.express.path-traversal-sendfile
  return { statusCode: 200, body: fs.readFileSync(path.join("/srv", payload.name), "utf8") };
};

// an `(event, index)` collection callback of the same shape is not a handler
auditEvents.forEach(async (event, index) => {
  const payload = JSON.parse(event.body);
  // ok: vygl.javascript.express.path-traversal-sendfile
  return { statusCode: 200, body: fs.readFileSync(path.join("/srv", payload.name), "utf8") };
});
