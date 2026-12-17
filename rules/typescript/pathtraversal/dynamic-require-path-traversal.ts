import express, { Request, Response } from 'express';
import * as path from 'path';

const app = express();

// --- req.query → require() ---
app.get('/plugin', (req: Request, res: Response) => {
  const name = req.query.plugin as string;
  // ruleid: vygl.typescript.pathtraversal.dynamic-require-path-traversal
  const plugin = require(name);
  res.json(plugin.info());
});

// --- req.params → import() ---
app.get('/module/:name', async (req: Request, res: Response) => {
  const name = req.params.name;
  // ruleid: vygl.typescript.pathtraversal.dynamic-require-path-traversal
  const mod = await import(name);
  res.json(mod);
});

// --- req.body → require with path construction ---
app.post('/load', (req: Request, res: Response) => {
  const handler = req.body.handler;
  // ruleid: vygl.typescript.pathtraversal.dynamic-require-path-traversal
  const m = require('./handlers/' + handler);
  res.json(m);
});

// --- req.query → import with concatenation ---
app.get('/ext', async (req: Request, res: Response) => {
  const ext = req.query.ext as string;
  // ruleid: vygl.typescript.pathtraversal.dynamic-require-path-traversal
  const mod = await import(`./extensions/${ext}`);
  res.json(mod);
});

// --- safe: constant module path ---
function loadFixed() {
  // ok: vygl.typescript.pathtraversal.dynamic-require-path-traversal
  const m = require('./fixed-module');
  return m;
}

// --- safe: numeric coercion sanitizes the module path segment ---
app.get('/locale', (req: Request, res: Response) => {
  const version = Number(req.query.v);
  // ok: vygl.typescript.pathtraversal.dynamic-require-path-traversal
  const locale = require('./locales/v' + version);
  res.json(locale);
});

// --- safe: parseInt sanitizes the module path segment ---
app.get('/schema', (req: Request, res: Response) => {
  const rev = parseInt(req.query.rev as string, 10);
  // ok: vygl.typescript.pathtraversal.dynamic-require-path-traversal
  const schema = require(`./schemas/rev-${rev}`);
  res.json(schema);
});

// --- safe: source-shaped member outside a request handler ---
// (the old unanchored rule treated any obj.query.x / obj.body.x as taint)
export function loadJobHandler(job: { body: { handler: string } }) {
  // ok: vygl.typescript.pathtraversal.dynamic-require-path-traversal
  return require('./handlers/' + job.body.handler);
}
