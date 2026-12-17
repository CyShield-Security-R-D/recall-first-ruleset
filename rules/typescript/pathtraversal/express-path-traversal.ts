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
