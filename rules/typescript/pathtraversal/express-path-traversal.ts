import express, { Request, Response } from 'express';
import * as fs from 'fs';
import * as path from 'path';

const app = express();
const BASE = '/srv/uploads';

// --- req.query.name → readFile ---
app.get('/file', (req: Request, res: Response) => {
  const name = req.query.name as string;
  // ruleid: vygl.typescript.pathtraversal.express-path-traversal
  fs.readFile(path.join(BASE, name), 'utf8', (err, data) => res.send(data));
});

// --- req.params.file → createReadStream ---
app.get('/stream/:file', (req: Request, res: Response) => {
  const file = req.params.file;
  // ruleid: vygl.typescript.pathtraversal.express-path-traversal
  fs.createReadStream(path.join(BASE, file)).pipe(res);
});

// --- req.body.filename → writeFile ---
app.post('/upload', (req: Request, res: Response) => {
  const dest = req.body.filename;
  // ruleid: vygl.typescript.pathtraversal.express-path-traversal
  fs.writeFileSync(path.join(BASE, dest), req.body.content);
  res.json({ ok: true });
});

// --- req.body.dest → appendFile ---
app.post('/append', (req: Request, res: Response) => {
  const dest = req.body.dest;
  // ruleid: vygl.typescript.pathtraversal.express-path-traversal
  fs.appendFileSync(path.join(BASE, dest), 'line\n');
  res.json({ ok: true });
});

// --- req.query.name → unlink ---
app.delete('/delete', (req: Request, res: Response) => {
  const name = req.query.name as string;
  // ruleid: vygl.typescript.pathtraversal.express-path-traversal
  fs.unlinkSync(path.join(BASE, name));
  res.json({ ok: true });
});

// --- req.query.name → rm ---
app.delete('/rm', (req: Request, res: Response) => {
  const name = req.query.name as string;
  // ruleid: vygl.typescript.pathtraversal.express-path-traversal
  fs.promises.rm(path.join(BASE, name)).then(() => res.json({ ok: true }));
});

// --- req.query.path → stat ---
app.get('/stat', (req: Request, res: Response) => {
  const p = req.query.path as string;
  // ruleid: vygl.typescript.pathtraversal.express-path-traversal
  fs.promises.stat(path.join(BASE, p)).then(s => res.json(s));
});

// --- req.body.dir → mkdir ---
app.post('/mkdir', (req: Request, res: Response) => {
  const dir = req.body.dir;
  // ruleid: vygl.typescript.pathtraversal.express-path-traversal
  fs.promises.mkdir(path.join(BASE, dir)).then(() => res.json({ ok: true }));
});

// --- res.sendFile with req.query ---
app.get('/send', (req: Request, res: Response) => {
  const file = req.query.file as string;
  // ruleid: vygl.typescript.pathtraversal.express-path-traversal
  res.sendFile(path.join(BASE, file));
});

// --- res.download with req.query ---
app.get('/dl', (req: Request, res: Response) => {
  const file = req.query.file as string;
  // ruleid: vygl.typescript.pathtraversal.express-path-traversal
  res.download(path.join(BASE, file));
});

// --- req.headers → readFileSync ---
app.get('/header-read', (req: Request, res: Response) => {
  const name = req.headers['x-file-name'] as string;
  // ruleid: vygl.typescript.pathtraversal.express-path-traversal
  const data = fs.readFileSync(path.join(BASE, name));
  res.send(data);
});

// --- createWriteStream ---
app.post('/ws', (req: Request, res: Response) => {
  const dest = req.body.dest;
  // ruleid: vygl.typescript.pathtraversal.express-path-traversal
  const ws = fs.createWriteStream(path.join(BASE, dest));
  res.json({ ok: true });
});

// --- chmod ---
app.post('/chmod', (req: Request, res: Response) => {
  const file = req.body.file;
  // ruleid: vygl.typescript.pathtraversal.express-path-traversal
  fs.chmodSync(path.join(BASE, file), 0o644);
  res.json({ ok: true });
});

// --- rename ---
app.post('/rename', (req: Request, res: Response) => {
  const from = req.body.from;
  // ruleid: vygl.typescript.pathtraversal.express-path-traversal
  fs.renameSync(path.join(BASE, from), path.join(BASE, 'dest.txt'));
  res.json({ ok: true });
});

// --- fs.promises.readFile direct ---
app.get('/read2', (req: Request, res: Response) => {
  const name = req.query.name as string;
  // ruleid: vygl.typescript.pathtraversal.express-path-traversal
  fs.promises.readFile(path.join(BASE, name)).then(d => res.send(d));
});

// --- req.cookies → readFile ---
app.get('/themed', (req: Request, res: Response) => {
  const theme = req.cookies.theme;
  // ruleid: vygl.typescript.pathtraversal.express-path-traversal
  const css = fs.readFileSync(path.join(BASE, theme));
  res.send(css);
});

// --- koa ctx.query → readFile ---
export const koaHandler = async (ctx: any) => {
  const name = ctx.query.file;
  // ruleid: vygl.typescript.pathtraversal.express-path-traversal
  ctx.body = fs.readFileSync(path.join(BASE, name));
};

// --- archive entry path → createWriteStream (zip-slip overlap) ---
export function extractAll(entries: Array<{ path: string }>) {
  for (const entry of entries) {
    // ruleid: vygl.typescript.pathtraversal.express-path-traversal
    fs.createWriteStream(path.join(BASE, entry.path));
  }
}

// --- safe: constant path, no user input ---
function serveStatic(res: Response) {
  // ok: vygl.typescript.pathtraversal.express-path-traversal
  fs.readFileSync('/srv/assets/logo.png');
}

// --- safe: numeric coercion sanitizes the path segment ---
app.get('/page', (req: Request, res: Response) => {
  const page = Number(req.query.page);
  // ok: vygl.typescript.pathtraversal.express-path-traversal
  fs.readFileSync(path.join(BASE, `page-${page}.html`));
  res.json({ ok: true });
});

// --- safe: parseInt sanitizes the path segment ---
app.get('/chunk', (req: Request, res: Response) => {
  const idx = parseInt(req.query.idx as string, 10);
  // ok: vygl.typescript.pathtraversal.express-path-traversal
  res.sendFile(path.join(BASE, `chunk-${idx}.bin`));
});

// --- safe: source-shaped members outside a request handler ---
// (the old unanchored rule treated any obj.query.x / obj.path as taint)
export function processJob(job: { query: { file: string }, path: string }) {
  // ok: vygl.typescript.pathtraversal.express-path-traversal
  fs.readFileSync(path.join(BASE, job.query.file));
  // ok: vygl.typescript.pathtraversal.express-path-traversal
  fs.createReadStream(path.join(BASE, job.path));
}

// --- safe: .path on a non-entry, non-request object ---
export function mountRoute(route: { path: string }) {
  // ok: vygl.typescript.pathtraversal.express-path-traversal
  fs.readFileSync(path.join(BASE, route.path));
}

// Array/iterator callback: an element that merely has `.body`/`.query`/`.params`
// field is not an HTTP request (the handler anchor is name-bound, not arity-bound).
export function iteratorCallbackLookalike(comments: any[]) {
  return comments.map((comment, index) => {
    const dest = comment.body.filename;
    // ok: vygl.typescript.pathtraversal.express-path-traversal
    fs.writeFileSync(path.join(BASE, dest), comment.body.content);
  });
}

// A callback registered inline on a router verb is a request handler whatever its
// parameters are called.
declare const lookalikeRouter: any;
lookalikeRouter.post('/lookalike', (comment, index) => {
    const dest = comment.body.filename;
    // ruleid: vygl.typescript.pathtraversal.express-path-traversal
    fs.writeFileSync(path.join(BASE, dest), comment.body.content);
});

// --- containment guard: resolve, prefix-check against the base, exit early ---
app.get('/guarded', (req: Request, res: Response) => {
  // ok: vygl.typescript.pathtraversal.express-path-traversal
  const target = path.resolve(BASE, String(req.query.name));
  if (!target.startsWith(BASE + path.sep)) {
    return res.status(403).send('forbidden');
  }
  // ok: vygl.typescript.pathtraversal.express-path-traversal
  fs.readFile(target, 'utf8', (err, data) => res.send(data));
});

app.get('/guarded-throw', (req: Request, res: Response) => {
  // ok: vygl.typescript.pathtraversal.express-path-traversal
  const target = path.join(BASE, String(req.query.name));
  if (path.relative(BASE, target).startsWith('..')) throw new Error('outside base');
  // ok: vygl.typescript.pathtraversal.express-path-traversal
  res.sendFile(target);
});

app.get('/dotdot-rejected', (req: Request, res: Response) => {
  const name = String(req.query.name);
  if (name.includes('..')) {
    return res.status(400).end();
  }
  // ok: vygl.typescript.pathtraversal.express-path-traversal
  fs.createReadStream(path.join(BASE, name)).pipe(res);
});

// Rejecting `..` does not stop an absolute path handed straight to fs / sendFile.
app.get('/dotdot-rejected-absolute', (req: Request, res: Response) => {
  const name = String(req.query.name);
  if (name.includes('..')) {
    return res.status(400).end();
  }
  // ruleid: vygl.typescript.pathtraversal.express-path-traversal
  res.sendFile(name);
});

// A prefix test on the raw value is not containment: `uploads/../../etc/passwd`.
app.get('/raw-prefix', (req: Request, res: Response) => {
  const name = String(req.query.name);
  if (!name.startsWith('uploads/')) return res.status(400).end();
  // ruleid: vygl.typescript.pathtraversal.express-path-traversal
  fs.readFile(name, 'utf8', (err, data) => res.send(data));
});

// Check-then-normalise: the prefix test ran on the raw value, the canonicalisation
// came afterwards, so `uploads/../../etc/passwd` passes the test and is then resolved.
app.get('/check-then-normalise', (req: Request, res: Response) => {
  let name = String(req.query.name);
  if (!name.startsWith('uploads/')) return res.status(400).end();
  name = path.resolve(name);
  // ruleid: vygl.typescript.pathtraversal.express-path-traversal
  fs.readFile(name, 'utf8', (err, data) => res.send(data));
});

// Safe twin: canonicalise first, then test the canonical path.
app.get('/normalise-then-check', (req: Request, res: Response) => {
  let name = String(req.query.name);
  name = path.resolve(name);
  if (!name.startsWith(BASE + path.sep)) return res.status(400).end();
  // ok: vygl.typescript.pathtraversal.express-path-traversal
  fs.readFile(name, 'utf8', (err, data) => res.send(data));
});

// A prefix check that does not stop the request is not a guard.
app.get('/logged-only', (req: Request, res: Response) => {
  // ruleid: vygl.typescript.pathtraversal.express-path-traversal
  const target = path.resolve(BASE, String(req.query.name));
  if (!target.startsWith(BASE)) {
    console.warn('suspicious path', target);
  }
  // ruleid: vygl.typescript.pathtraversal.express-path-traversal
  fs.readFile(target, 'utf8', (err, data) => res.send(data));
});

// `.open(...)` on a non-fs receiver is not a filesystem sink.
app.get('/popup', (req: Request, res: Response) => {
  const popups: any = {};
  // ok: vygl.typescript.pathtraversal.express-path-traversal
  popups.open(String(req.query.name), '_blank');
  res.end();
});

// TypeScript: a first parameter typed as an HTTP request is a request whatever it
// is called; a parameter of an unrelated type is not.
export async function typedRequestLookalike(comment: Request, index: Response) {
    const dest = comment.body.filename;
    // ruleid: vygl.typescript.pathtraversal.express-path-traversal
    fs.writeFileSync(path.join(BASE, dest), comment.body.content);
}

export async function typedOtherLookalike(comment: ReviewComment, index: number) {
    const dest = comment.body.filename;
    // ok: vygl.typescript.pathtraversal.express-path-traversal
    fs.writeFileSync(path.join(BASE, dest), comment.body.content);
}

// A positive prefix test (hidden-file filter) is not a containment check: only a
// negated `startsWith` that exits early proves the path stayed under its base.
app.get('/dotfile-filter', (req: Request, res: Response) => {
  const name = String(req.query.name);
  if (name.startsWith('.')) {
    return res.status(400).end();
  }
  // ruleid: vygl.typescript.pathtraversal.express-path-traversal
  fs.createReadStream(name).pipe(res);
});

// A handler is also recognised by a conventional response parameter name, an Express
// `next` parameter, a handler-typed binding, or a wrapper passed to a router verb.
export async function resNamedLookalike(comment, res) {
    const dest = comment.body.filename;
    // ruleid: vygl.typescript.pathtraversal.express-path-traversal
    fs.writeFileSync(path.join(BASE, dest), comment.body.content);
}

export const nextNamedLookalike = async (comment, index, next) => {
    const dest = comment.body.filename;
    // ruleid: vygl.typescript.pathtraversal.express-path-traversal
    fs.writeFileSync(path.join(BASE, dest), comment.body.content);
};

export const handlerTypedLookalike: RequestHandler = async (comment, index) => {
    const dest = comment.body.filename;
    // ruleid: vygl.typescript.pathtraversal.express-path-traversal
    fs.writeFileSync(path.join(BASE, dest), comment.body.content);
};

lookalikeRouter.get('/wrapped', asyncWrap(async (comment, index) => {
    const dest = comment.body.filename;
    // ruleid: vygl.typescript.pathtraversal.express-path-traversal
    fs.writeFileSync(path.join(BASE, dest), comment.body.content);
}));

// ... but a two-parameter function of an unrelated type, or an (err, res) client
// callback, is not a request handler.
export const comparatorTypedLookalike: Comparator = (comment, index) => {
    const dest = comment.body.filename;
    // ok: vygl.typescript.pathtraversal.express-path-traversal
    fs.writeFileSync(path.join(BASE, dest), comment.body.content);
};

// A `..` test on the *joined* path is not a guard: path.join/resolve have already
// collapsed the `..` segments, so the check can never fire.
app.get('/dotdot-after-join', (req: Request, res: Response) => {
  // ruleid: vygl.typescript.pathtraversal.express-path-traversal
  const joined = path.join(BASE, req.query.f as string);
  if (joined.includes('..')) {
    return res.status(400).end();
  }
  streamToClient(joined, res);
});

// A filesystem-only method name is a sink on any receiver (injected / wrapped fs).
declare const storage: any;
app.get('/wrapped-fs', (req: Request, res: Response) => {
  // ruleid: vygl.typescript.pathtraversal.express-path-traversal
  res.send(storage.readFileSync(String(req.query.name)));
});

// A project request type (`RequestWithUser`, `TypedRequestBody<T>`) is an HTTP request as
// well, and so is the first parameter of a Koa-style `(c, next)` middleware ...
export async function projectRequestTypeLookalike(comment: RequestWithUser, index: number) {
    const dest = comment.body.filename;
    // ruleid: vygl.typescript.pathtraversal.express-path-traversal
    fs.writeFileSync(path.join(BASE, dest), comment.body.content);
}

export const nextSecondLookalike = async (comment, next) => {
    const dest = comment.body.filename;
    // ruleid: vygl.typescript.pathtraversal.express-path-traversal
    fs.writeFileSync(path.join(BASE, dest), comment.body.content);
};

// ... but an outgoing `RequestOptions` object or an `(err, next)` continuation is not.
export async function requestOptionsLookalike(comment: RequestOptions, index: number) {
    const dest = comment.body.filename;
    // ok: vygl.typescript.pathtraversal.express-path-traversal
    fs.writeFileSync(path.join(BASE, dest), comment.body.content);
}

export const errNextLookalike = async (err, next) => {
    const dest = err.body.filename;
    // ok: vygl.typescript.pathtraversal.express-path-traversal
    fs.writeFileSync(path.join(BASE, dest), err.body.content);
};
