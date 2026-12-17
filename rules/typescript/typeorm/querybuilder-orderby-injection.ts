declare const repo: any;

export function bad1(req: any, res: any) {
  // ruleid: vygl.typescript.typeorm.querybuilder-orderby-injection
  return repo.createQueryBuilder("u").orderBy(req.query.sort).getMany();
}

export function bad2(req: any, res: any) {
  const col = req.body.column;
  // ruleid: vygl.typescript.typeorm.querybuilder-orderby-injection
  return repo.createQueryBuilder("u").orderBy(`u.${col}`, "ASC").getMany();
}

export function bad3(req: any, res: any) {
  // ruleid: vygl.typescript.typeorm.querybuilder-orderby-injection
  return repo.createQueryBuilder("u").addGroupBy(req.params.g).getMany();
}

export function bad4(req: any, res: any) {
  // ruleid: vygl.typescript.typeorm.querybuilder-orderby-injection
  return repo.createQueryBuilder("u").addSelect(req.query.field).getMany();
}

export function ok1() {
  // ok: vygl.typescript.typeorm.querybuilder-orderby-injection
  return repo.createQueryBuilder("u").orderBy("u.createdAt", "DESC").getMany();
}

export function ok2(req: any, res: any) {
  const dir = req.query.dir === "asc" ? "ASC" : "DESC";
  // ok: vygl.typescript.typeorm.querybuilder-orderby-injection
  return repo.createQueryBuilder("u").orderBy("u.name", dir).getMany();
}

// ---- ANCHORED-SOURCE REGRESSIONS ----

declare const cfg: any;

// Source-shaped member on a non-request object outside any handler: the old
// unanchored rule treated `cfg.query.sort` as tainted request data.
export async function okNotARequest() {
  // ok: vygl.typescript.typeorm.querybuilder-orderby-injection
  return repo.createQueryBuilder("u").orderBy(cfg.query.sort).getMany();
}

// Numeric coercion sanitizer: Number() output cannot carry SQL identifiers.
export function okNumericPage(req: any, res: any) {
  const page = Number(req.query.page);
  // ok: vygl.typescript.typeorm.querybuilder-orderby-injection
  return repo.createQueryBuilder("u").addSelect(`u.col_${page}`).getMany();
}

// Array/iterator callback: an element that merely has `.body`/`.query`/`.params`
// field is not an HTTP request (the handler anchor is name-bound, not arity-bound).
export function iteratorCallbackLookalike(comments: any[]) {
  return comments.map((comment, index) => {
    // ok: vygl.typescript.typeorm.querybuilder-orderby-injection
    return repo.createQueryBuilder("u").orderBy(comment.query.sort).getMany();
  });
}

// A callback registered inline on a router verb is a request handler whatever its
// parameters are called.
declare const lookalikeRouter: any;
lookalikeRouter.post('/lookalike', (comment, index) => {
    // ruleid: vygl.typescript.typeorm.querybuilder-orderby-injection
    return repo.createQueryBuilder("u").orderBy(comment.query.sort).getMany();
});

export function staticFromLookalike(req: any, res: any) {
  // Buffer.from / Array.from on request data are not query-builder calls.
  // ok: vygl.typescript.typeorm.querybuilder-orderby-injection
  const raw = Buffer.from(req.query.sort, "utf8");
  // ok: vygl.typescript.typeorm.querybuilder-orderby-injection
  const chars = Array.from(req.query.sort);
  return [raw, chars];
}

declare const TenantScope: any;
export function customStaticBuilder(req: any, res: any) {
  // a user-defined class is not a JavaScript built-in: still reported
  // ruleid: vygl.typescript.typeorm.querybuilder-orderby-injection
  return TenantScope.from(req.query.table, "t").getRawMany();
}

export function dynamicFrom(req: any, res: any) {
  // ruleid: vygl.typescript.typeorm.querybuilder-orderby-injection
  return repo.manager.createQueryBuilder().select("*").from(req.query.table, "t").getRawMany();
}

// TypeScript: a first parameter typed as an HTTP request is a request whatever it
// is called; a parameter of an unrelated type is not.
export async function typedRequestLookalike(comment: Request, index: Response) {
    // ruleid: vygl.typescript.typeorm.querybuilder-orderby-injection
    return repo.createQueryBuilder("u").orderBy(comment.query.sort).getMany();
}

export async function typedOtherLookalike(comment: ReviewComment, index: number) {
    // ok: vygl.typescript.typeorm.querybuilder-orderby-injection
    return repo.createQueryBuilder("u").orderBy(comment.query.sort).getMany();
}

// A handler is also recognised by a conventional response parameter name, an Express
// `next` parameter, a handler-typed binding, or a wrapper passed to a router verb.
export async function resNamedLookalike(comment, res) {
    // ruleid: vygl.typescript.typeorm.querybuilder-orderby-injection
    return repo.createQueryBuilder("u").orderBy(comment.query.sort).getMany();
}

export const nextNamedLookalike = async (comment, index, next) => {
    // ruleid: vygl.typescript.typeorm.querybuilder-orderby-injection
    return repo.createQueryBuilder("u").orderBy(comment.query.sort).getMany();
};

export const handlerTypedLookalike: RequestHandler = async (comment, index) => {
    // ruleid: vygl.typescript.typeorm.querybuilder-orderby-injection
    return repo.createQueryBuilder("u").orderBy(comment.query.sort).getMany();
};

lookalikeRouter.get('/wrapped', asyncWrap(async (comment, index) => {
    // ruleid: vygl.typescript.typeorm.querybuilder-orderby-injection
    return repo.createQueryBuilder("u").orderBy(comment.query.sort).getMany();
}));

// ... but a two-parameter function of an unrelated type, or an (err, res) client
// callback, is not a request handler.
export const comparatorTypedLookalike: Comparator = (comment, index) => {
    // ok: vygl.typescript.typeorm.querybuilder-orderby-injection
    return repo.createQueryBuilder("u").orderBy(comment.query.sort).getMany();
};

// A project request type (`RequestWithUser`, `TypedRequestBody<T>`) is an HTTP request as
// well, and so is the first parameter of a Koa-style `(c, next)` middleware ...
export async function projectRequestTypeLookalike(comment: RequestWithUser, index: number) {
    // ruleid: vygl.typescript.typeorm.querybuilder-orderby-injection
    return repo.createQueryBuilder("u").orderBy(comment.query.sort).getMany();
}

export const nextSecondLookalike = async (comment, next) => {
    // ruleid: vygl.typescript.typeorm.querybuilder-orderby-injection
    return repo.createQueryBuilder("u").orderBy(comment.query.sort).getMany();
};

// ... but an outgoing `RequestOptions` object or an `(err, next)` continuation is not.
export async function requestOptionsLookalike(comment: RequestOptions, index: number) {
    // ok: vygl.typescript.typeorm.querybuilder-orderby-injection
    return repo.createQueryBuilder("u").orderBy(comment.query.sort).getMany();
}

export const errNextLookalike = async (err, next) => {
    // ok: vygl.typescript.typeorm.querybuilder-orderby-injection
    return repo.createQueryBuilder("u").orderBy(err.query.sort).getMany();
};
