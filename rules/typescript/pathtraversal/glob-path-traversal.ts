import express, { Request, Response } from 'express';
import glob from 'glob';
import fg from 'fast-glob';
import { globby } from 'globby';
import * as path from 'path';

const app = express();

// --- req.query → glob.sync ---
app.get('/search', async (req: Request, res: Response) => {
  const pattern = req.query.pattern as string;
  // ruleid: vygl.typescript.pathtraversal.glob-path-traversal
  const files = glob.sync(pattern);
  res.json(files);
});

// --- req.query → fast-glob async ---
app.get('/fg', async (req: Request, res: Response) => {
  const pattern = req.query.pattern as string;
  // ruleid: vygl.typescript.pathtraversal.glob-path-traversal
  const files = await fg(pattern);
  res.json(files);
});

// --- req.body → fast-glob sync ---
app.post('/fgsync', (req: Request, res: Response) => {
  const pattern = req.body.pattern;
  // ruleid: vygl.typescript.pathtraversal.glob-path-traversal
  const files = fg.sync(pattern);
  res.json(files);
});

// --- req.query → globby ---
app.get('/globby', async (req: Request, res: Response) => {
  const pattern = req.query.pattern as string;
  // ruleid: vygl.typescript.pathtraversal.glob-path-traversal
  const files = await globby(pattern);
  res.json(files);
});

// --- req.params → glob.sync with concatenation ---
app.get('/browse/:dir', (req: Request, res: Response) => {
  const dir = req.params.dir;
  const pattern = dir + '/**';
  // ruleid: vygl.typescript.pathtraversal.glob-path-traversal
  const files = glob.sync(pattern);
  res.json(files);
});

// --- safe: constant glob pattern, no user input ---
function listAssets(): string[] {
  // ok: vygl.typescript.pathtraversal.glob-path-traversal
  return glob.sync('/srv/assets/**/*.js');
}

// --- safe: numeric coercion sanitizes the glob segment ---
app.get('/year', (req: Request, res: Response) => {
  const year = Number(req.query.year);
  // ok: vygl.typescript.pathtraversal.glob-path-traversal
  const files = glob.sync(`/srv/reports/${year}/*.pdf`);
  res.json(files);
});

// --- safe: parseInt sanitizes the glob segment ---
app.get('/batch', (req: Request, res: Response) => {
  const batch = parseInt(req.query.batch as string, 10);
  // ok: vygl.typescript.pathtraversal.glob-path-traversal
  const files = glob.sync(`/srv/batches/batch-${batch}/**`);
  res.json(files);
});

// --- safe: source-shaped member outside a request handler ---
// (the old unanchored rule treated any obj.query.x / obj.body.x as taint)
export async function scanJob(job: { body: { pattern: string } }) {
  // ok: vygl.typescript.pathtraversal.glob-path-traversal
  return await fg(job.body.pattern);
}
