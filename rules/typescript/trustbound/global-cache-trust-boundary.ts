import express from 'express';
import NodeCache from 'node-cache';

const app = express();
app.use(express.json());
const cache = new NodeCache();
const userCache = new Map<string, any>();

// app.locals poisoning from body
app.post('/config', (req, res) => {
  // ruleid: vygl.typescript.trustbound.global-cache-trust-boundary
  app.locals.theme = req.body.theme;
  res.json({ ok: true });
});

// app.set from query
app.get('/set-setting', (req, res) => {
  // ruleid: vygl.typescript.trustbound.global-cache-trust-boundary
  app.set('feature', req.query.flag);
  res.json({ ok: true });
});

// node-cache: cache.set from body — cross-tenant poisoning
app.post('/cache-user', (req, res) => {
  const key = req.body.userId;
  // ruleid: vygl.typescript.trustbound.global-cache-trust-boundary
  cache.set(key, req.body.profile);
  res.json({ ok: true });
});

// Map: set from request params — global map poisoning
app.post('/map-user', (req, res) => {
  // ruleid: vygl.typescript.trustbound.global-cache-trust-boundary
  userCache.set(req.params.id, req.body);
  res.json({ ok: true });
});

// global property from headers
app.use((req, res, next) => {
  // ruleid: vygl.typescript.trustbound.global-cache-trust-boundary
  global.currentTenant = req.headers['x-tenant'];
  next();
});

// app.locals with constant value — safe
app.get('/safe-version', (_req, res) => {
  // ok: vygl.typescript.trustbound.global-cache-trust-boundary
  app.locals.version = '2.0.0';
  res.json({ ok: true });
});

// Safe — schema-validated (zod) before entering the shared cache
app.post('/safe-validated-cache', (req, res) => {
  const profile = profileSchema.parse(req.body);
  // ok: vygl.typescript.trustbound.global-cache-trust-boundary
  userCache.set(profile.id, profile);
  res.json({ ok: true });
});

// Not a request handler: startup code seeding the cache from a config object.
// The old unanchored rule flagged this because `cfg.body.defaults` matched
// the free-metavariable source $REQ.body.$F.
export function seedCache(cfg: BootstrapConfig) {
  // ok: vygl.typescript.trustbound.global-cache-trust-boundary
  cache.set('defaults', cfg.body.defaults);
}

// Array/iterator callback: an element that merely has `.body`/`.query`/`.params`
// field is not an HTTP request (the handler anchor is name-bound, not arity-bound).
export function iteratorCallbackLookalike(comments: any[]) {
  return comments.map((comment, index) => {
    // ok: vygl.typescript.trustbound.global-cache-trust-boundary
    app.locals.theme = comment.body.theme;
  });
}

// A callback registered inline on a router verb is a request handler whatever its
// parameters are called.
declare const lookalikeRouter: any;
lookalikeRouter.post('/lookalike', (comment, index) => {
    // ruleid: vygl.typescript.trustbound.global-cache-trust-boundary
    app.locals.theme = comment.body.theme;
});

// `.set(...)` on per-request objects (Headers, URLSearchParams, FormData) is not a shared store.
app.get('/proxy', (req, res) => {
  const headers = new Headers();
  // ok: vygl.typescript.trustbound.global-cache-trust-boundary
  headers.set('x-forwarded-user', req.query.user as string);
  const params = new URLSearchParams();
  // ok: vygl.typescript.trustbound.global-cache-trust-boundary
  params.set('q', req.query.q as string);
  // ok: vygl.typescript.trustbound.global-cache-trust-boundary
  res.set('x-echo', req.query.echo as string);
  res.json({ ok: true });
});

// A shared Map under an arbitrary name is still bound by its constructor.
const byTenant = new Map<string, unknown>();
app.post('/tenant/:id', (req, res) => {
  // ruleid: vygl.typescript.trustbound.global-cache-trust-boundary
  byTenant.set(req.params.id, req.body);
  res.json({ ok: true });
});

// TypeScript: a first parameter typed as an HTTP request is a request whatever it
// is called; a parameter of an unrelated type is not.
export async function typedRequestLookalike(comment: Request, index: Response) {
    // ruleid: vygl.typescript.trustbound.global-cache-trust-boundary
    app.locals.theme = comment.body.theme;
}

export async function typedOtherLookalike(comment: ReviewComment, index: number) {
    // ok: vygl.typescript.trustbound.global-cache-trust-boundary
    app.locals.theme = comment.body.theme;
}

// A handler is also recognised by a conventional response parameter name, an Express
// `next` parameter, a handler-typed binding, or a wrapper passed to a router verb.
export async function resNamedLookalike(comment, res) {
    // ruleid: vygl.typescript.trustbound.global-cache-trust-boundary
    app.locals.theme = comment.body.theme;
}

export const nextNamedLookalike = async (comment, index, next) => {
    // ruleid: vygl.typescript.trustbound.global-cache-trust-boundary
    app.locals.theme = comment.body.theme;
};

export const handlerTypedLookalike: RequestHandler = async (comment, index) => {
    // ruleid: vygl.typescript.trustbound.global-cache-trust-boundary
    app.locals.theme = comment.body.theme;
};

// ... but a two-parameter function of an unrelated type, or an (err, res) client
// callback, is not a request handler.
export const comparatorTypedLookalike: Comparator = (comment, index) => {
    // ok: vygl.typescript.trustbound.global-cache-trust-boundary
    app.locals.sortKey = comment.body.theme;
};

lookalikeRouter.get('/wrapped', asyncWrap(async (comment, index) => {
    // ruleid: vygl.typescript.trustbound.global-cache-trust-boundary
    app.locals.theme = comment.body.theme;
}));

// A project request type (`RequestWithUser`, `TypedRequestBody<T>`) is an HTTP request as
// well, and so is the first parameter of a Koa-style `(c, next)` middleware ...
export async function projectRequestTypeLookalike(comment: RequestWithUser, index: number) {
    // ruleid: vygl.typescript.trustbound.global-cache-trust-boundary
    app.locals.theme = comment.body.theme;
}

export const nextSecondLookalike = async (comment, next) => {
    // ruleid: vygl.typescript.trustbound.global-cache-trust-boundary
    app.locals.theme = comment.body.theme;
};

// ... but an outgoing `RequestOptions` object or an `(err, next)` continuation is not.
export async function requestOptionsLookalike(comment: RequestOptions, index: number) {
    // ok: vygl.typescript.trustbound.global-cache-trust-boundary
    app.locals.theme = comment.body.theme;
}

export const errNextLookalike = async (err, next) => {
    // ok: vygl.typescript.trustbound.global-cache-trust-boundary
    app.locals.theme = err.body.theme;
};
