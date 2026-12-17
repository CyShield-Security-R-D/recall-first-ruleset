import { Sequelize, QueryTypes } from 'sequelize';

declare const sequelize: any;
declare const UserModel: any;

// ---- TRUE POSITIVES ----

export async function bad1(req: any, res: any) {
  const name = req.body.name;
  // ruleid: vygl.typescript.sequelize.raw-query-injection
  return sequelize.query("SELECT * FROM users WHERE name = '" + name + "'");
}

export async function bad2(req: any, res: any) {
  const id = req.query.id;
  // ruleid: vygl.typescript.sequelize.raw-query-injection
  return sequelize.query(`SELECT * FROM orders WHERE user_id = ${id}`, { type: QueryTypes.SELECT });
}

export async function bad3(req: any, res: any) {
  // ruleid: vygl.typescript.sequelize.raw-query-injection
  return sequelize.query("DELETE FROM sessions WHERE token = '" + req.headers.authorization + "'");
}

export async function bad4(req: any, res: any) {
  const col = req.query.sortBy;
  // ruleid: vygl.typescript.sequelize.raw-query-injection
  return UserModel.findAll({ order: Sequelize.literal(col) });
}

export async function bad5(req: any, res: any) {
  const frag = req.body.filter;
  // ruleid: vygl.typescript.sequelize.raw-query-injection
  return UserModel.findAll({ where: sequelize.literal(frag) });
}

// ---- TRUE NEGATIVES ----

export async function ok1(req: any, res: any) {
  // ok: vygl.typescript.sequelize.raw-query-injection
  return sequelize.query("SELECT * FROM users WHERE id = :id", {
    replacements: { id: req.body.id },
    type: QueryTypes.SELECT,
  });
}

export async function ok2(req: any, res: any) {
  // ok: vygl.typescript.sequelize.raw-query-injection
  return sequelize.query("SELECT * FROM users WHERE id = $1", {
    bind: [req.body.id],
    type: QueryTypes.SELECT,
  });
}

export async function ok3() {
  // ok: vygl.typescript.sequelize.raw-query-injection
  return sequelize.query("SELECT COUNT(*) FROM users");
}

export async function ok4() {
  // ok: vygl.typescript.sequelize.raw-query-injection
  return UserModel.findAll({ order: Sequelize.literal("created_at DESC") });
}

// ---- ANCHORED-SOURCE REGRESSIONS ----

declare const cfg: any;

// Source-shaped member on a non-request object outside any handler: the old
// unanchored rule treated `cfg.body.name` as tainted request data.
export async function okNotARequest() {
  // ok: vygl.typescript.sequelize.raw-query-injection
  return sequelize.query("SELECT * FROM users WHERE name = '" + cfg.body.name + "'");
}

// Array/iterator callback: an element that merely has `.body`/`.query`/`.params`
// field is not an HTTP request (the handler anchor is name-bound, not arity-bound).
export function iteratorCallbackLookalike(comments: any[]) {
  return comments.map((comment, index) => {
    const name = comment.body.name;
    // ok: vygl.typescript.sequelize.raw-query-injection
    return sequelize.query("SELECT * FROM users WHERE name = '" + name + "'");
  });
}

// A callback registered inline on a router verb is a request handler whatever its
// parameters are called.
declare const lookalikeRouter: any;
lookalikeRouter.post('/lookalike', (comment, index) => {
    const name = comment.body.name;
    // ruleid: vygl.typescript.sequelize.raw-query-injection
    return sequelize.query("SELECT * FROM users WHERE name = '" + name + "'");
});

// TypeScript: a first parameter typed as an HTTP request is a request whatever it
// is called; a parameter of an unrelated type is not.
export async function typedRequestLookalike(comment: Request, index: Response) {
    const name = comment.body.name;
    // ruleid: vygl.typescript.sequelize.raw-query-injection
    return sequelize.query("SELECT * FROM users WHERE name = '" + name + "'");
}

export async function typedOtherLookalike(comment: ReviewComment, index: number) {
    const name = comment.body.name;
    // ok: vygl.typescript.sequelize.raw-query-injection
    return sequelize.query("SELECT * FROM users WHERE name = '" + name + "'");
}

// A handler is also recognised by a conventional response parameter name, an Express
// `next` parameter, a handler-typed binding, or a wrapper passed to a router verb.
export async function resNamedLookalike(comment, res) {
    const name = comment.body.name;
    // ruleid: vygl.typescript.sequelize.raw-query-injection
    return sequelize.query("SELECT * FROM users WHERE name = '" + name + "'");
}

export const nextNamedLookalike = async (comment, index, next) => {
    const name = comment.body.name;
    // ruleid: vygl.typescript.sequelize.raw-query-injection
    return sequelize.query("SELECT * FROM users WHERE name = '" + name + "'");
};

export const handlerTypedLookalike: RequestHandler = async (comment, index) => {
    const name = comment.body.name;
    // ruleid: vygl.typescript.sequelize.raw-query-injection
    return sequelize.query("SELECT * FROM users WHERE name = '" + name + "'");
};

lookalikeRouter.get('/wrapped', asyncWrap(async (comment, index) => {
    const name = comment.body.name;
    // ruleid: vygl.typescript.sequelize.raw-query-injection
    return sequelize.query("SELECT * FROM users WHERE name = '" + name + "'");
}));

// ... but a two-parameter function of an unrelated type, or an (err, res) client
// callback, is not a request handler.
export const comparatorTypedLookalike: Comparator = (comment, index) => {
    const name = comment.body.name;
    // ok: vygl.typescript.sequelize.raw-query-injection
    return sequelize.query("SELECT * FROM users WHERE name = '" + name + "'");
};

// A project request type (`RequestWithUser`, `TypedRequestBody<T>`) is an HTTP request as
// well, and so is the first parameter of a Koa-style `(c, next)` middleware ...
export async function projectRequestTypeLookalike(comment: RequestWithUser, index: number) {
    const name = comment.body.name;
    // ruleid: vygl.typescript.sequelize.raw-query-injection
    return sequelize.query("SELECT * FROM users WHERE name = '" + name + "'");
}

export const nextSecondLookalike = async (comment, next) => {
    const name = comment.body.name;
    // ruleid: vygl.typescript.sequelize.raw-query-injection
    return sequelize.query("SELECT * FROM users WHERE name = '" + name + "'");
};

// ... but an outgoing `RequestOptions` object or an `(err, next)` continuation is not.
export async function requestOptionsLookalike(comment: RequestOptions, index: number) {
    const name = comment.body.name;
    // ok: vygl.typescript.sequelize.raw-query-injection
    return sequelize.query("SELECT * FROM users WHERE name = '" + name + "'");
}

export const errNextLookalike = async (err, next) => {
    const name = err.body.name;
    // ok: vygl.typescript.sequelize.raw-query-injection
    return sequelize.query("SELECT * FROM users WHERE name = '" + name + "'");
};
