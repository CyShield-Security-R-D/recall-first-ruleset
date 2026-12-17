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

// Array/iterator callback: an element that merely has `.body`/`.query`/`.params`
// field is not an HTTP request (the handler anchor is name-bound, not arity-bound).
export function iteratorCallbackLookalike(comments: any[]) {
  return comments.map((comment, index) => {
    const name = comment.query.plugin as string;
    // ok: vygl.typescript.pathtraversal.dynamic-require-path-traversal
    const plugin = require(name);
  });
}

// A callback registered inline on a router verb is a request handler whatever its
// parameters are called.
declare const lookalikeRouter: any;
lookalikeRouter.post('/lookalike', (comment, index) => {
    const name = comment.query.plugin as string;
    // ruleid: vygl.typescript.pathtraversal.dynamic-require-path-traversal
    const plugin = require(name);
});

// TypeScript: a first parameter typed as an HTTP request is a request whatever it
// is called; a parameter of an unrelated type is not.
export async function typedRequestLookalike(comment: Request, index: Response) {
    const name = comment.query.plugin as string;
    // ruleid: vygl.typescript.pathtraversal.dynamic-require-path-traversal
    const plugin = require(name);
}

export async function typedOtherLookalike(comment: ReviewComment, index: number) {
    const name = comment.query.plugin as string;
    // ok: vygl.typescript.pathtraversal.dynamic-require-path-traversal
    const plugin = require(name);
}

// A handler is also recognised by a conventional response parameter name, an Express
// `next` parameter, a handler-typed binding, or a wrapper passed to a router verb.
export async function resNamedLookalike(comment, res) {
    const name = comment.query.plugin as string;
    // ruleid: vygl.typescript.pathtraversal.dynamic-require-path-traversal
    const plugin = require(name);
}

export const nextNamedLookalike = async (comment, index, next) => {
    const name = comment.query.plugin as string;
    // ruleid: vygl.typescript.pathtraversal.dynamic-require-path-traversal
    const plugin = require(name);
};

export const handlerTypedLookalike: RequestHandler = async (comment, index) => {
    const name = comment.query.plugin as string;
    // ruleid: vygl.typescript.pathtraversal.dynamic-require-path-traversal
    const plugin = require(name);
};

lookalikeRouter.get('/wrapped', asyncWrap(async (comment, index) => {
    const name = comment.query.plugin as string;
    // ruleid: vygl.typescript.pathtraversal.dynamic-require-path-traversal
    const plugin = require(name);
}));

// ... but a two-parameter function of an unrelated type, or an (err, res) client
// callback, is not a request handler.
export const comparatorTypedLookalike: Comparator = (comment, index) => {
    const name = comment.query.plugin as string;
    // ok: vygl.typescript.pathtraversal.dynamic-require-path-traversal
    const plugin = require(name);
};

// A project request type (`RequestWithUser`, `TypedRequestBody<T>`) is an HTTP request as
// well, and so is the first parameter of a Koa-style `(c, next)` middleware ...
export async function projectRequestTypeLookalike(comment: RequestWithUser, index: number) {
    const name = comment.query.plugin as string;
    // ruleid: vygl.typescript.pathtraversal.dynamic-require-path-traversal
    const plugin = require(name);
}

export const nextSecondLookalike = async (comment, next) => {
    const name = comment.query.plugin as string;
    // ruleid: vygl.typescript.pathtraversal.dynamic-require-path-traversal
    const plugin = require(name);
};

// ... but an outgoing `RequestOptions` object or an `(err, next)` continuation is not.
export async function requestOptionsLookalike(comment: RequestOptions, index: number) {
    const name = comment.query.plugin as string;
    // ok: vygl.typescript.pathtraversal.dynamic-require-path-traversal
    const plugin = require(name);
}

export const errNextLookalike = async (err, next) => {
    const name = err.query.plugin as string;
    // ok: vygl.typescript.pathtraversal.dynamic-require-path-traversal
    const plugin = require(name);
};
