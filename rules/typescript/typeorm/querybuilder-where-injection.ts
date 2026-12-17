declare const repo: any;

export function bad1(req: any, res: any) {
  // ruleid: vygl.typescript.typeorm.querybuilder-where-injection
  return repo.createQueryBuilder("u").where("u.name = '" + req.body.name + "'").getMany();
}

export function bad2(req: any, res: any) {
  const role = req.query.role;
  // ruleid: vygl.typescript.typeorm.querybuilder-where-injection
  return repo.createQueryBuilder("u").andWhere(`u.role = '${role}'`).getMany();
}

export function bad3(req: any, res: any) {
  // ruleid: vygl.typescript.typeorm.querybuilder-where-injection
  return repo.createQueryBuilder("u").orWhere("u.email = " + req.params.email).getMany();
}

export function bad4(req: any, res: any) {
  // ruleid: vygl.typescript.typeorm.querybuilder-where-injection
  return repo.createQueryBuilder("u").having(`COUNT(*) > ${req.query.n}`).getMany();
}

export function ok1(name: string) {
  // ok: vygl.typescript.typeorm.querybuilder-where-injection
  return repo.createQueryBuilder("u").where("u.name = :name", { name }).getMany();
}

export function ok2(req: any, res: any) {
  // ok: vygl.typescript.typeorm.querybuilder-where-injection
  return repo.createQueryBuilder("u").andWhere("u.role = :role", { role: req.body.role }).getMany();
}

// ---- ANCHORED-SOURCE REGRESSIONS ----

declare const cfg: any;

// Source-shaped member on a non-request object outside any handler: the old
// unanchored rule treated `cfg.query.role` as tainted request data.
export async function okNotARequest() {
  // ok: vygl.typescript.typeorm.querybuilder-where-injection
  return repo.createQueryBuilder("u").where(`u.role = '${cfg.query.role}'`).getMany();
}

// Array/iterator callback: an element that merely has `.body`/`.query`/`.params`
// field is not an HTTP request (the handler anchor is name-bound, not arity-bound).
export function iteratorCallbackLookalike(comments: any[]) {
  return comments.map((comment, index) => {
    // ok: vygl.typescript.typeorm.querybuilder-where-injection
    return repo.createQueryBuilder("u").where("u.name = '" + comment.body.name + "'").getMany();
  });
}

// A callback registered inline on a router verb is a request handler whatever its
// parameters are called.
declare const lookalikeRouter: any;
lookalikeRouter.post('/lookalike', (comment, index) => {
    // ruleid: vygl.typescript.typeorm.querybuilder-where-injection
    return repo.createQueryBuilder("u").where("u.name = '" + comment.body.name + "'").getMany();
});

// TypeScript: a first parameter typed as an HTTP request is a request whatever it
// is called; a parameter of an unrelated type is not.
export async function typedRequestLookalike(comment: Request, index: Response) {
    // ruleid: vygl.typescript.typeorm.querybuilder-where-injection
    return repo.createQueryBuilder("u").where("u.name = '" + comment.body.name + "'").getMany();
}

export async function typedOtherLookalike(comment: ReviewComment, index: number) {
    // ok: vygl.typescript.typeorm.querybuilder-where-injection
    return repo.createQueryBuilder("u").where("u.name = '" + comment.body.name + "'").getMany();
}

// A handler is also recognised by a conventional response parameter name, an Express
// `next` parameter, a handler-typed binding, or a wrapper passed to a router verb.
export async function resNamedLookalike(comment, res) {
    // ruleid: vygl.typescript.typeorm.querybuilder-where-injection
    return repo.createQueryBuilder("u").where("u.name = '" + comment.body.name + "'").getMany();
}

export const nextNamedLookalike = async (comment, index, next) => {
    // ruleid: vygl.typescript.typeorm.querybuilder-where-injection
    return repo.createQueryBuilder("u").where("u.name = '" + comment.body.name + "'").getMany();
};

export const handlerTypedLookalike: RequestHandler = async (comment, index) => {
    // ruleid: vygl.typescript.typeorm.querybuilder-where-injection
    return repo.createQueryBuilder("u").where("u.name = '" + comment.body.name + "'").getMany();
};

lookalikeRouter.get('/wrapped', asyncWrap(async (comment, index) => {
    // ruleid: vygl.typescript.typeorm.querybuilder-where-injection
    return repo.createQueryBuilder("u").where("u.name = '" + comment.body.name + "'").getMany();
}));

// ... but a two-parameter function of an unrelated type, or an (err, res) client
// callback, is not a request handler.
export const comparatorTypedLookalike: Comparator = (comment, index) => {
    // ok: vygl.typescript.typeorm.querybuilder-where-injection
    return repo.createQueryBuilder("u").where("u.name = '" + comment.body.name + "'").getMany();
};

// A project request type (`RequestWithUser`, `TypedRequestBody<T>`) is an HTTP request as
// well, and so is the first parameter of a Koa-style `(c, next)` middleware ...
export async function projectRequestTypeLookalike(comment: RequestWithUser, index: number) {
    // ruleid: vygl.typescript.typeorm.querybuilder-where-injection
    return repo.createQueryBuilder("u").where("u.name = '" + comment.body.name + "'").getMany();
}

export const nextSecondLookalike = async (comment, next) => {
    // ruleid: vygl.typescript.typeorm.querybuilder-where-injection
    return repo.createQueryBuilder("u").where("u.name = '" + comment.body.name + "'").getMany();
};

// ... but an outgoing `RequestOptions` object or an `(err, next)` continuation is not.
export async function requestOptionsLookalike(comment: RequestOptions, index: number) {
    // ok: vygl.typescript.typeorm.querybuilder-where-injection
    return repo.createQueryBuilder("u").where("u.name = '" + comment.body.name + "'").getMany();
}

export const errNextLookalike = async (err, next) => {
    // ok: vygl.typescript.typeorm.querybuilder-where-injection
    return repo.createQueryBuilder("u").where("u.name = '" + err.body.name + "'").getMany();
};
