import { PrismaClient, Prisma } from '@prisma/client';
import { Request } from 'express';

const prisma = new PrismaClient();

export async function sortedUsers(req: Request, res: any) {
  const sort = req.query.sort as string;
  // ruleid: vygl.typescript.prisma.prisma-raw-untrusted
  return prisma.$queryRaw`SELECT * FROM users ORDER BY ${Prisma.raw(sort)}`;
}

export async function filteredUsers(req: Request, res: any) {
  const clause = req.body.where;
  // ruleid: vygl.typescript.prisma.prisma-raw-untrusted
  const fragment = Prisma.raw(clause);
  return prisma.$queryRaw`SELECT * FROM users WHERE ${fragment}`;
}

export async function sortedSafe(req: Request, res: any) {
  const dir = req.query.dir === 'desc' ? 'DESC' : 'ASC';
  // ok: vygl.typescript.prisma.prisma-raw-untrusted
  return prisma.$queryRaw`SELECT * FROM users ORDER BY name ${Prisma.raw(dir)}`;
}

// ---- ANCHORED-SOURCE REGRESSIONS ----

declare const cfg: any;

// Source-shaped member on a non-request object outside any handler: the old
// unanchored rule treated `cfg.query.sort` as tainted request data.
export async function okNotARequest() {
  // ok: vygl.typescript.prisma.prisma-raw-untrusted
  return prisma.$queryRaw`SELECT * FROM users ORDER BY ${Prisma.raw(cfg.query.sort)}`;
}

// Numeric coercion sanitizer regression.
export async function okNumericLimit(req: Request, res: any) {
  const n = Number(req.query.limit);
  // ok: vygl.typescript.prisma.prisma-raw-untrusted
  return prisma.$queryRaw`SELECT * FROM users LIMIT ${Prisma.raw(String(n))}`;
}

// Array/iterator callback: an element that merely has `.body`/`.query`/`.params`
// field is not an HTTP request (the handler anchor is name-bound, not arity-bound).
export function iteratorCallbackLookalike(comments: any[]) {
  return comments.map((comment, index) => {
    const sort = comment.query.sort as string;
    // ok: vygl.typescript.prisma.prisma-raw-untrusted
    return prisma.$queryRaw`SELECT * FROM users ORDER BY ${Prisma.raw(sort)}`;
  });
}

// A callback registered inline on a router verb is a request handler whatever its
// parameters are called.
declare const lookalikeRouter: any;
lookalikeRouter.post('/lookalike', (comment, index) => {
    const sort = comment.query.sort as string;
    // ruleid: vygl.typescript.prisma.prisma-raw-untrusted
    return prisma.$queryRaw`SELECT * FROM users ORDER BY ${Prisma.raw(sort)}`;
});

// TypeScript: a first parameter typed as an HTTP request is a request whatever it
// is called; a parameter of an unrelated type is not.
export async function typedRequestLookalike(comment: Request, index: Response) {
    const sort = comment.query.sort as string;
    // ruleid: vygl.typescript.prisma.prisma-raw-untrusted
    return prisma.$queryRaw`SELECT * FROM users ORDER BY ${Prisma.raw(sort)}`;
}

export async function typedOtherLookalike(comment: ReviewComment, index: number) {
    const sort = comment.query.sort as string;
    // ok: vygl.typescript.prisma.prisma-raw-untrusted
    return prisma.$queryRaw`SELECT * FROM users ORDER BY ${Prisma.raw(sort)}`;
}

// A handler is also recognised by a conventional response parameter name, an Express
// `next` parameter, a handler-typed binding, or a wrapper passed to a router verb.
export async function resNamedLookalike(comment, res) {
    const sort = comment.query.sort as string;
    // ruleid: vygl.typescript.prisma.prisma-raw-untrusted
    return prisma.$queryRaw`SELECT * FROM users ORDER BY ${Prisma.raw(sort)}`;
}

export const nextNamedLookalike = async (comment, index, next) => {
    const sort = comment.query.sort as string;
    // ruleid: vygl.typescript.prisma.prisma-raw-untrusted
    return prisma.$queryRaw`SELECT * FROM users ORDER BY ${Prisma.raw(sort)}`;
};

export const handlerTypedLookalike: RequestHandler = async (comment, index) => {
    const sort = comment.query.sort as string;
    // ruleid: vygl.typescript.prisma.prisma-raw-untrusted
    return prisma.$queryRaw`SELECT * FROM users ORDER BY ${Prisma.raw(sort)}`;
};

lookalikeRouter.get('/wrapped', asyncWrap(async (comment, index) => {
    const sort = comment.query.sort as string;
    // ruleid: vygl.typescript.prisma.prisma-raw-untrusted
    return prisma.$queryRaw`SELECT * FROM users ORDER BY ${Prisma.raw(sort)}`;
}));

// ... but a two-parameter function of an unrelated type, or an (err, res) client
// callback, is not a request handler.
export const comparatorTypedLookalike: Comparator = (comment, index) => {
    const sort = comment.query.sort as string;
    // ok: vygl.typescript.prisma.prisma-raw-untrusted
    return prisma.$queryRaw`SELECT * FROM users ORDER BY ${Prisma.raw(sort)}`;
};

// A project request type (`RequestWithUser`, `TypedRequestBody<T>`) is an HTTP request as
// well, and so is the first parameter of a Koa-style `(c, next)` middleware ...
export async function projectRequestTypeLookalike(comment: RequestWithUser, index: number) {
    const sort = comment.query.sort as string;
    // ruleid: vygl.typescript.prisma.prisma-raw-untrusted
    return prisma.$queryRaw`SELECT * FROM users ORDER BY ${Prisma.raw(sort)}`;
}

export const nextSecondLookalike = async (comment, next) => {
    const sort = comment.query.sort as string;
    // ruleid: vygl.typescript.prisma.prisma-raw-untrusted
    return prisma.$queryRaw`SELECT * FROM users ORDER BY ${Prisma.raw(sort)}`;
};

// ... but an outgoing `RequestOptions` object or an `(err, next)` continuation is not.
export async function requestOptionsLookalike(comment: RequestOptions, index: number) {
    const sort = comment.query.sort as string;
    // ok: vygl.typescript.prisma.prisma-raw-untrusted
    return prisma.$queryRaw`SELECT * FROM users ORDER BY ${Prisma.raw(sort)}`;
}

export const errNextLookalike = async (err, next) => {
    const sort = err.query.sort as string;
    // ok: vygl.typescript.prisma.prisma-raw-untrusted
    return prisma.$queryRaw`SELECT * FROM users ORDER BY ${Prisma.raw(sort)}`;
};
