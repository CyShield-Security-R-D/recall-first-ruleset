import { DataSource } from "typeorm";

declare const dataSource: any;
declare const manager: any;
declare const repo: any;
declare const queryRunner: any;

export async function bad1(req: any, res: any) {
  // ruleid: vygl.typescript.typeorm.raw-query-injection
  return dataSource.query("SELECT * FROM users WHERE name = '" + req.body.name + "'");
}

export async function bad2(req: any, res: any) {
  const id = req.query.id;
  // ruleid: vygl.typescript.typeorm.raw-query-injection
  return manager.query(`SELECT * FROM users WHERE id = ${id}`);
}

export async function bad3(req: any, res: any) {
  // ruleid: vygl.typescript.typeorm.raw-query-injection
  return repo.query(`DELETE FROM logs WHERE ip = '${req.headers.xff}'`);
}

export async function bad4(req: any, res: any) {
  // ruleid: vygl.typescript.typeorm.raw-query-injection
  return queryRunner.query("UPDATE t SET v = " + req.params.v);
}

export async function ok1(id: number) {
  // ok: vygl.typescript.typeorm.raw-query-injection
  return dataSource.query("SELECT * FROM users WHERE id = $1", [id]);
}

export async function ok2(req: any, res: any) {
  const id = parseInt(req.query.id, 10);
  // ok: vygl.typescript.typeorm.raw-query-injection
  return manager.query(`SELECT * FROM users WHERE id = ${id}`);
}

export async function ok3() {
  // ok: vygl.typescript.typeorm.raw-query-injection
  return repo.query("SELECT COUNT(*) FROM users");
}

// ---- ANCHORED-SOURCE REGRESSIONS ----

declare const cfg: any;

// Source-shaped member on a non-request object outside any handler: the old
// unanchored rule treated `cfg.params.v` as tainted request data.
export async function okNotARequest() {
  // ok: vygl.typescript.typeorm.raw-query-injection
  return dataSource.query("UPDATE t SET v = " + cfg.params.v);
}

// Array/iterator callback: an element that merely has `.body`/`.query`/`.params`
// field is not an HTTP request (the handler anchor is name-bound, not arity-bound).
export function iteratorCallbackLookalike(comments: any[]) {
  return comments.map((comment, index) => {
    // ok: vygl.typescript.typeorm.raw-query-injection
    return dataSource.query("SELECT * FROM users WHERE name = '" + comment.body.name + "'");
  });
}

// A callback registered inline on a router verb is a request handler whatever its
// parameters are called.
declare const lookalikeRouter: any;
lookalikeRouter.post('/lookalike', (comment, index) => {
    // ruleid: vygl.typescript.typeorm.raw-query-injection
    return dataSource.query("SELECT * FROM users WHERE name = '" + comment.body.name + "'");
});

// TypeScript: a first parameter typed as an HTTP request is a request whatever it
// is called; a parameter of an unrelated type is not.
export async function typedRequestLookalike(comment: Request, index: Response) {
    // ruleid: vygl.typescript.typeorm.raw-query-injection
    return dataSource.query("SELECT * FROM users WHERE name = '" + comment.body.name + "'");
}

export async function typedOtherLookalike(comment: ReviewComment, index: number) {
    // ok: vygl.typescript.typeorm.raw-query-injection
    return dataSource.query("SELECT * FROM users WHERE name = '" + comment.body.name + "'");
}

// A handler is also recognised by a conventional response parameter name, an Express
// `next` parameter, a handler-typed binding, or a wrapper passed to a router verb.
export async function resNamedLookalike(comment, res) {
    // ruleid: vygl.typescript.typeorm.raw-query-injection
    return dataSource.query("SELECT * FROM users WHERE name = '" + comment.body.name + "'");
}

export const nextNamedLookalike = async (comment, index, next) => {
    // ruleid: vygl.typescript.typeorm.raw-query-injection
    return dataSource.query("SELECT * FROM users WHERE name = '" + comment.body.name + "'");
};

export const handlerTypedLookalike: RequestHandler = async (comment, index) => {
    // ruleid: vygl.typescript.typeorm.raw-query-injection
    return dataSource.query("SELECT * FROM users WHERE name = '" + comment.body.name + "'");
};

lookalikeRouter.get('/wrapped', asyncWrap(async (comment, index) => {
    // ruleid: vygl.typescript.typeorm.raw-query-injection
    return dataSource.query("SELECT * FROM users WHERE name = '" + comment.body.name + "'");
}));

// ... but a two-parameter function of an unrelated type, or an (err, res) client
// callback, is not a request handler.
export const comparatorTypedLookalike: Comparator = (comment, index) => {
    // ok: vygl.typescript.typeorm.raw-query-injection
    return dataSource.query("SELECT * FROM users WHERE name = '" + comment.body.name + "'");
};

// A project request type (`RequestWithUser`, `TypedRequestBody<T>`) is an HTTP request as
// well, and so is the first parameter of a Koa-style `(c, next)` middleware ...
export async function projectRequestTypeLookalike(comment: RequestWithUser, index: number) {
    // ruleid: vygl.typescript.typeorm.raw-query-injection
    return dataSource.query("SELECT * FROM users WHERE name = '" + comment.body.name + "'");
}

export const nextSecondLookalike = async (comment, next) => {
    // ruleid: vygl.typescript.typeorm.raw-query-injection
    return dataSource.query("SELECT * FROM users WHERE name = '" + comment.body.name + "'");
};

// ... but an outgoing `RequestOptions` object or an `(err, next)` continuation is not.
export async function requestOptionsLookalike(comment: RequestOptions, index: number) {
    // ok: vygl.typescript.typeorm.raw-query-injection
    return dataSource.query("SELECT * FROM users WHERE name = '" + comment.body.name + "'");
}

export const errNextLookalike = async (err, next) => {
    // ok: vygl.typescript.typeorm.raw-query-injection
    return dataSource.query("SELECT * FROM users WHERE name = '" + err.body.name + "'");
};
