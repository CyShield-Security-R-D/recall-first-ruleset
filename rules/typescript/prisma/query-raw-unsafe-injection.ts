import { PrismaClient } from '@prisma/client';
import { Request, Response } from 'express';

const prisma = new PrismaClient();

export async function searchUsers(req: Request, res: Response) {
  const name = req.query.name;
  // ruleid: vygl.typescript.prisma.query-raw-unsafe-injection
  const rows = await prisma.$queryRawUnsafe(`SELECT * FROM users WHERE name = '${name}'`);
  res.json(rows);
}

export async function deleteUser(req: Request, res: Response) {
  const id = req.body.id;
  // ruleid: vygl.typescript.prisma.query-raw-unsafe-injection
  await prisma.$executeRawUnsafe('DELETE FROM users WHERE id = ' + id);
  res.sendStatus(204);
}

export async function lookupById(req: Request, res: Response) {
  const id = Number(req.params.id);
  // ok: vygl.typescript.prisma.query-raw-unsafe-injection
  const rows = await prisma.$queryRawUnsafe('SELECT * FROM users WHERE id = $1', id);
  res.json(rows);
}

export async function listAll(_req: Request, res: Response) {
  // ok: vygl.typescript.prisma.query-raw-unsafe-injection
  const rows = await prisma.$queryRawUnsafe('SELECT * FROM users');
  res.json(rows);
}

// ---- ANCHORED-SOURCE REGRESSIONS ----

declare const cfg: any;

// Source-shaped member on a non-request object outside any handler: the old
// unanchored rule treated `cfg.query.region` as tainted request data.
export async function okNotARequest() {
  // ok: vygl.typescript.prisma.query-raw-unsafe-injection
  return prisma.$queryRawUnsafe(`SELECT * FROM users WHERE region = '${cfg.query.region}'`);
}

// Array/iterator callback: an element that merely has `.body`/`.query`/`.params`
// field is not an HTTP request (the handler anchor is name-bound, not arity-bound).
export function iteratorCallbackLookalike(comments: any[]) {
  return comments.map(async (comment, index) => {
    const name = comment.query.name;
    // ok: vygl.typescript.prisma.query-raw-unsafe-injection
    const rows = await prisma.$queryRawUnsafe(`SELECT * FROM users WHERE name = '${name}'`);
  });
}

// A callback registered inline on a router verb is a request handler whatever its
// parameters are called.
declare const lookalikeRouter: any;
lookalikeRouter.post('/lookalike', async (comment, index) => {
    const name = comment.query.name;
    // ruleid: vygl.typescript.prisma.query-raw-unsafe-injection
    const rows = await prisma.$queryRawUnsafe(`SELECT * FROM users WHERE name = '${name}'`);
});

// TypeScript: a first parameter typed as an HTTP request is a request whatever it
// is called; a parameter of an unrelated type is not.
export async function typedRequestLookalike(comment: Request, index: Response) {
    const name = comment.query.name;
    // ruleid: vygl.typescript.prisma.query-raw-unsafe-injection
    const rows = await prisma.$queryRawUnsafe(`SELECT * FROM users WHERE name = '${name}'`);
}

export async function typedOtherLookalike(comment: ReviewComment, index: number) {
    const name = comment.query.name;
    // ok: vygl.typescript.prisma.query-raw-unsafe-injection
    const rows = await prisma.$queryRawUnsafe(`SELECT * FROM users WHERE name = '${name}'`);
}

// A handler is also recognised by a conventional response parameter name, an Express
// `next` parameter, a handler-typed binding, or a wrapper passed to a router verb.
export async function resNamedLookalike(comment, res) {
    const name = comment.query.name;
    // ruleid: vygl.typescript.prisma.query-raw-unsafe-injection
    const rows = await prisma.$queryRawUnsafe(`SELECT * FROM users WHERE name = '${name}'`);
}

export const nextNamedLookalike = async (comment, index, next) => {
    const name = comment.query.name;
    // ruleid: vygl.typescript.prisma.query-raw-unsafe-injection
    const rows = await prisma.$queryRawUnsafe(`SELECT * FROM users WHERE name = '${name}'`);
};

export const handlerTypedLookalike: RequestHandler = async (comment, index) => {
    const name = comment.query.name;
    // ruleid: vygl.typescript.prisma.query-raw-unsafe-injection
    const rows = await prisma.$queryRawUnsafe(`SELECT * FROM users WHERE name = '${name}'`);
};

lookalikeRouter.get('/wrapped', asyncWrap(async (comment, index) => {
    const name = comment.query.name;
    // ruleid: vygl.typescript.prisma.query-raw-unsafe-injection
    const rows = await prisma.$queryRawUnsafe(`SELECT * FROM users WHERE name = '${name}'`);
}));

// ... but a two-parameter function of an unrelated type, or an (err, res) client
// callback, is not a request handler.
export const comparatorTypedLookalike: Comparator = (comment, index) => {
    const name = comment.query.name;
    // ok: vygl.typescript.prisma.query-raw-unsafe-injection
    const rows = await prisma.$queryRawUnsafe(`SELECT * FROM users WHERE name = '${name}'`);
};

// A project request type (`RequestWithUser`, `TypedRequestBody<T>`) is an HTTP request as
// well, and so is the first parameter of a Koa-style `(c, next)` middleware ...
export async function projectRequestTypeLookalike(comment: RequestWithUser, index: number) {
    const name = comment.query.name;
    // ruleid: vygl.typescript.prisma.query-raw-unsafe-injection
    const rows = await prisma.$queryRawUnsafe(`SELECT * FROM users WHERE name = '${name}'`);
}

export const nextSecondLookalike = async (comment, next) => {
    const name = comment.query.name;
    // ruleid: vygl.typescript.prisma.query-raw-unsafe-injection
    const rows = await prisma.$queryRawUnsafe(`SELECT * FROM users WHERE name = '${name}'`);
};

// ... but an outgoing `RequestOptions` object or an `(err, next)` continuation is not.
export async function requestOptionsLookalike(comment: RequestOptions, index: number) {
    const name = comment.query.name;
    // ok: vygl.typescript.prisma.query-raw-unsafe-injection
    const rows = await prisma.$queryRawUnsafe(`SELECT * FROM users WHERE name = '${name}'`);
}

export const errNextLookalike = async (err, next) => {
    const name = err.query.name;
    // ok: vygl.typescript.prisma.query-raw-unsafe-injection
    const rows = await prisma.$queryRawUnsafe(`SELECT * FROM users WHERE name = '${name}'`);
};
