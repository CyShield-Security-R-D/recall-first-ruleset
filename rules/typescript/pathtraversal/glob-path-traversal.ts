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

// Array/iterator callback: an element that merely has `.body`/`.query`/`.params`
// field is not an HTTP request (the handler anchor is name-bound, not arity-bound).
export function iteratorCallbackLookalike(comments: any[]) {
  return comments.map((comment, index) => {
    const pattern = comment.query.pattern as string;
    // ok: vygl.typescript.pathtraversal.glob-path-traversal
    const files = glob.sync(pattern);
  });
}

// A callback registered inline on a router verb is a request handler whatever its
// parameters are called.
declare const lookalikeRouter: any;
lookalikeRouter.post('/lookalike', (comment, index) => {
    const pattern = comment.query.pattern as string;
    // ruleid: vygl.typescript.pathtraversal.glob-path-traversal
    const files = glob.sync(pattern);
});

// TypeScript: a first parameter typed as an HTTP request is a request whatever it
// is called; a parameter of an unrelated type is not.
export async function typedRequestLookalike(comment: Request, index: Response) {
    const pattern = comment.query.pattern as string;
    // ruleid: vygl.typescript.pathtraversal.glob-path-traversal
    const files = glob.sync(pattern);
}

export async function typedOtherLookalike(comment: ReviewComment, index: number) {
    const pattern = comment.query.pattern as string;
    // ok: vygl.typescript.pathtraversal.glob-path-traversal
    const files = glob.sync(pattern);
}

// A handler is also recognised by a conventional response parameter name, an Express
// `next` parameter, a handler-typed binding, or a wrapper passed to a router verb.
export async function resNamedLookalike(comment, res) {
    const pattern = comment.query.pattern as string;
    // ruleid: vygl.typescript.pathtraversal.glob-path-traversal
    const files = glob.sync(pattern);
}

export const nextNamedLookalike = async (comment, index, next) => {
    const pattern = comment.query.pattern as string;
    // ruleid: vygl.typescript.pathtraversal.glob-path-traversal
    const files = glob.sync(pattern);
};

export const handlerTypedLookalike: RequestHandler = async (comment, index) => {
    const pattern = comment.query.pattern as string;
    // ruleid: vygl.typescript.pathtraversal.glob-path-traversal
    const files = glob.sync(pattern);
};

lookalikeRouter.get('/wrapped', asyncWrap(async (comment, index) => {
    const pattern = comment.query.pattern as string;
    // ruleid: vygl.typescript.pathtraversal.glob-path-traversal
    const files = glob.sync(pattern);
}));

// ... but a two-parameter function of an unrelated type, or an (err, res) client
// callback, is not a request handler.
export const comparatorTypedLookalike: Comparator = (comment, index) => {
    const pattern = comment.query.pattern as string;
    // ok: vygl.typescript.pathtraversal.glob-path-traversal
    const files = glob.sync(pattern);
};

// A project request type (`RequestWithUser`, `TypedRequestBody<T>`) is an HTTP request as
// well, and so is the first parameter of a Koa-style `(c, next)` middleware ...
export async function projectRequestTypeLookalike(comment: RequestWithUser, index: number) {
    const pattern = comment.query.pattern as string;
    // ruleid: vygl.typescript.pathtraversal.glob-path-traversal
    const files = glob.sync(pattern);
}

export const nextSecondLookalike = async (comment, next) => {
    const pattern = comment.query.pattern as string;
    // ruleid: vygl.typescript.pathtraversal.glob-path-traversal
    const files = glob.sync(pattern);
};

// ... but an outgoing `RequestOptions` object or an `(err, next)` continuation is not.
export async function requestOptionsLookalike(comment: RequestOptions, index: number) {
    const pattern = comment.query.pattern as string;
    // ok: vygl.typescript.pathtraversal.glob-path-traversal
    const files = glob.sync(pattern);
}

export const errNextLookalike = async (err, next) => {
    const pattern = err.query.pattern as string;
    // ok: vygl.typescript.pathtraversal.glob-path-traversal
    const files = glob.sync(pattern);
};
