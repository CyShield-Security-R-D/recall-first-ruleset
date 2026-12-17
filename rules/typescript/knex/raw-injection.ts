import Knex from 'knex';

declare const knex: any;
declare const db: any;

// ---- TRUE POSITIVES ----

export async function bad1(req: any, res: any) {
  // ruleid: vygl.typescript.knex.raw-injection
  return knex.raw("SELECT * FROM users WHERE name = '" + req.body.name + "'");
}

export async function bad2(req: any, res: any) {
  const col = req.query.orderBy;
  // ruleid: vygl.typescript.knex.raw-injection
  return db('products').orderByRaw(col);
}

export async function bad3(req: any, res: any) {
  const filter = req.query.filter;
  // ruleid: vygl.typescript.knex.raw-injection
  return db('users').whereRaw(`name = '${filter}'`);
}

export async function bad4(req: any, res: any) {
  const cond = req.body.having;
  // ruleid: vygl.typescript.knex.raw-injection
  return db('orders').groupBy('status').havingRaw(cond);
}

export async function bad5(req: any, res: any) {
  // ruleid: vygl.typescript.knex.raw-injection
  return db('logs').joinRaw("JOIN sessions ON sessions.user_id = " + req.query.uid);
}

export async function bad6(req: any, res: any) {
  const grp = req.body.group;
  // ruleid: vygl.typescript.knex.raw-injection
  return db('events').groupByRaw(grp);
}

// ---- TRUE NEGATIVES ----

export async function ok1(req: any, res: any) {
  // ok: vygl.typescript.knex.raw-injection
  return knex.raw("SELECT * FROM users WHERE id = ?", [req.body.id]);
}

export async function ok2(req: any, res: any) {
  // ok: vygl.typescript.knex.raw-injection
  return db('users').whereRaw("id = ?", [req.query.id]);
}

export async function ok3() {
  // ok: vygl.typescript.knex.raw-injection
  return knex.raw("SELECT COUNT(*) FROM users");
}

export async function ok4(req: any, res: any) {
  // ok: vygl.typescript.knex.raw-injection
  return db('products').orderByRaw("created_at DESC");
}

// ---- ANCHORED-SOURCE REGRESSIONS ----

declare const cfg: any;

// Source-shaped member on a non-request object outside any handler: the old
// unanchored rule treated `cfg.params.id` as tainted request data.
export async function okNotARequest() {
  // ok: vygl.typescript.knex.raw-injection
  return knex.raw("SELECT * FROM users WHERE id = " + cfg.params.id);
}

// Array/iterator callback: an element that merely has `.body`/`.query`/`.params`
// field is not an HTTP request (the handler anchor is name-bound, not arity-bound).
export function iteratorCallbackLookalike(comments: any[]) {
  return comments.map((comment, index) => {
    // ok: vygl.typescript.knex.raw-injection
    return knex.raw("SELECT * FROM users WHERE name = '" + comment.body.name + "'");
  });
}

// A callback registered inline on a router verb is a request handler whatever its
// parameters are called.
declare const lookalikeRouter: any;
lookalikeRouter.post('/lookalike', (comment, index) => {
    // ruleid: vygl.typescript.knex.raw-injection
    return knex.raw("SELECT * FROM users WHERE name = '" + comment.body.name + "'");
});

// TypeScript: a first parameter typed as an HTTP request is a request whatever it
// is called; a parameter of an unrelated type is not.
export async function typedRequestLookalike(comment: Request, index: Response) {
    // ruleid: vygl.typescript.knex.raw-injection
    return knex.raw("SELECT * FROM users WHERE name = '" + comment.body.name + "'");
}

export async function typedOtherLookalike(comment: ReviewComment, index: number) {
    // ok: vygl.typescript.knex.raw-injection
    return knex.raw("SELECT * FROM users WHERE name = '" + comment.body.name + "'");
}

// A handler is also recognised by a conventional response parameter name, an Express
// `next` parameter, a handler-typed binding, or a wrapper passed to a router verb.
export async function resNamedLookalike(comment, res) {
    // ruleid: vygl.typescript.knex.raw-injection
    return knex.raw("SELECT * FROM users WHERE name = '" + comment.body.name + "'");
}

export const nextNamedLookalike = async (comment, index, next) => {
    // ruleid: vygl.typescript.knex.raw-injection
    return knex.raw("SELECT * FROM users WHERE name = '" + comment.body.name + "'");
};

export const handlerTypedLookalike: RequestHandler = async (comment, index) => {
    // ruleid: vygl.typescript.knex.raw-injection
    return knex.raw("SELECT * FROM users WHERE name = '" + comment.body.name + "'");
};

lookalikeRouter.get('/wrapped', asyncWrap(async (comment, index) => {
    // ruleid: vygl.typescript.knex.raw-injection
    return knex.raw("SELECT * FROM users WHERE name = '" + comment.body.name + "'");
}));

// ... but a two-parameter function of an unrelated type, or an (err, res) client
// callback, is not a request handler.
export const comparatorTypedLookalike: Comparator = (comment, index) => {
    // ok: vygl.typescript.knex.raw-injection
    return knex.raw("SELECT * FROM users WHERE name = '" + comment.body.name + "'");
};

// A project request type (`RequestWithUser`, `TypedRequestBody<T>`) is an HTTP request as
// well, and so is the first parameter of a Koa-style `(c, next)` middleware ...
export async function projectRequestTypeLookalike(comment: RequestWithUser, index: number) {
    // ruleid: vygl.typescript.knex.raw-injection
    return knex.raw("SELECT * FROM users WHERE name = '" + comment.body.name + "'");
}

export const nextSecondLookalike = async (comment, next) => {
    // ruleid: vygl.typescript.knex.raw-injection
    return knex.raw("SELECT * FROM users WHERE name = '" + comment.body.name + "'");
};

// ... but an outgoing `RequestOptions` object or an `(err, next)` continuation is not.
export async function requestOptionsLookalike(comment: RequestOptions, index: number) {
    // ok: vygl.typescript.knex.raw-injection
    return knex.raw("SELECT * FROM users WHERE name = '" + comment.body.name + "'");
}

export const errNextLookalike = async (err, next) => {
    // ok: vygl.typescript.knex.raw-injection
    return knex.raw("SELECT * FROM users WHERE name = '" + err.body.name + "'");
};
