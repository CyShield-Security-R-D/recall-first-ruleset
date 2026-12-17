import { NextRequest, NextResponse } from 'next/server';
import { pool, client } from '@/lib/db';
import { prisma } from '@/lib/prisma';
import knex from 'knex';
import { Sequelize } from 'sequelize';

declare const db: any;
declare const knexDb: any;
declare const sequelize: any;
declare const mssqlRequest: any;

// ---- pg / generic pool ----

export async function GET(request: NextRequest) {
  const id = request.nextUrl.searchParams.get('id');
  // ruleid: vygl.typescript.nextjs.route-handler-sql-injection
  const rows = await pool.query(`SELECT * FROM users WHERE id = ${id}`);
  return NextResponse.json(rows);
}

export async function legacyHandler(req: any, res: any) {
  const name = req.query.name;
  // ruleid: vygl.typescript.nextjs.route-handler-sql-injection
  const rows = await pool.execute('SELECT * FROM accounts WHERE name = ' + name);
  res.json(rows);
}

// ---- Prisma ----

export async function POST(request: NextRequest) {
  const body = await request.json();
  // ruleid: vygl.typescript.nextjs.route-handler-sql-injection
  const rows = await prisma.$queryRawUnsafe(`SELECT * FROM t WHERE name = '${body.name}'`);
  return NextResponse.json(rows);
}

export async function DELETE(request: NextRequest) {
  const id = request.nextUrl.searchParams.get('id');
  // ruleid: vygl.typescript.nextjs.route-handler-sql-injection
  await prisma.$executeRawUnsafe("DELETE FROM items WHERE id = " + id);
  return NextResponse.json({ ok: true });
}

// ---- Knex ----

export async function getByFilter(request: NextRequest) {
  const col = request.nextUrl.searchParams.get('sortBy');
  // ruleid: vygl.typescript.nextjs.route-handler-sql-injection
  return knexDb('users').orderByRaw(col);
}

export async function getWithWhere(request: NextRequest) {
  const filter = request.nextUrl.searchParams.get('filter');
  // ruleid: vygl.typescript.nextjs.route-handler-sql-injection
  return knexDb('users').whereRaw(filter);
}

// ---- Sequelize ----

export async function getSequelize(req: any, res: any) {
  const id = req.query.id;
  // ruleid: vygl.typescript.nextjs.route-handler-sql-injection
  return sequelize.query(`SELECT * FROM users WHERE id = ${id}`);
}

export async function getSeqLiteral(req: any, res: any) {
  const col = req.query.orderBy;
  // ruleid: vygl.typescript.nextjs.route-handler-sql-injection
  return db.findAll({ order: Sequelize.literal(col) });
}

// ---- mssql ----

export async function getMssql(req: any, res: any) {
  const name = req.body.name;
  // ruleid: vygl.typescript.nextjs.route-handler-sql-injection
  return mssqlRequest.batch("SELECT * FROM users WHERE name = '" + name + "'");
}

// ---- Safe variants ----

export async function safeGet(request: NextRequest) {
  const id = request.nextUrl.searchParams.get('id');
  // ok: vygl.typescript.nextjs.route-handler-sql-injection
  const rows = await pool.query('SELECT * FROM users WHERE id = $1', [id]);
  return NextResponse.json(rows);
}

export async function safeKnex(request: NextRequest) {
  const id = request.nextUrl.searchParams.get('id');
  // ok: vygl.typescript.nextjs.route-handler-sql-injection
  return knexDb('users').where('id', id);
}

// Array/iterator callback: an element that merely has `.body`/`.query`/`.params`
// field is not an HTTP request (the handler anchor is name-bound, not arity-bound).
export function iteratorCallbackLookalike(comments: any[]) {
  return comments.map(async (comment, index) => {
    const name = comment.query.name;
    // ok: vygl.typescript.nextjs.route-handler-sql-injection
    const rows = await pool.execute('SELECT * FROM accounts WHERE name = ' + name);
  });
}

// A callback registered inline on a router verb is a request handler whatever its
// parameters are called.
declare const lookalikeRouter: any;
lookalikeRouter.post('/lookalike', async (comment, index) => {
    const name = comment.query.name;
    // ruleid: vygl.typescript.nextjs.route-handler-sql-injection
    const rows = await pool.execute('SELECT * FROM accounts WHERE name = ' + name);
});

// TypeScript: a first parameter typed as an HTTP request is a request whatever it
// is called; a parameter of an unrelated type is not.
export async function typedRequestLookalike(comment: Request, index: Response) {
    const name = comment.query.name;
    // ruleid: vygl.typescript.nextjs.route-handler-sql-injection
    const rows = await pool.execute('SELECT * FROM accounts WHERE name = ' + name);
}

export async function typedOtherLookalike(comment: ReviewComment, index: number) {
    const name = comment.query.name;
    // ok: vygl.typescript.nextjs.route-handler-sql-injection
    const rows = await pool.execute('SELECT * FROM accounts WHERE name = ' + name);
}

// A handler is also recognised by a conventional response parameter name, an Express
// `next` parameter, a handler-typed binding, or a wrapper passed to a router verb.
export async function resNamedLookalike(comment, res) {
    const name = comment.query.name;
    // ruleid: vygl.typescript.nextjs.route-handler-sql-injection
    const rows = await pool.execute('SELECT * FROM accounts WHERE name = ' + name);
}

export const nextNamedLookalike = async (comment, index, next) => {
    const name = comment.query.name;
    // ruleid: vygl.typescript.nextjs.route-handler-sql-injection
    const rows = await pool.execute('SELECT * FROM accounts WHERE name = ' + name);
};

export const handlerTypedLookalike: RequestHandler = async (comment, index) => {
    const name = comment.query.name;
    // ruleid: vygl.typescript.nextjs.route-handler-sql-injection
    const rows = await pool.execute('SELECT * FROM accounts WHERE name = ' + name);
};

lookalikeRouter.get('/wrapped', asyncWrap(async (comment, index) => {
    const name = comment.query.name;
    // ruleid: vygl.typescript.nextjs.route-handler-sql-injection
    const rows = await pool.execute('SELECT * FROM accounts WHERE name = ' + name);
}));

// ... but a two-parameter function of an unrelated type, or an (err, res) client
// callback, is not a request handler.
export const comparatorTypedLookalike: Comparator = (comment, index) => {
    const name = comment.query.name;
    // ok: vygl.typescript.nextjs.route-handler-sql-injection
    const rows = await pool.execute('SELECT * FROM accounts WHERE name = ' + name);
};

// A project request type (`RequestWithUser`, `TypedRequestBody<T>`) is an HTTP request as
// well, and so is the first parameter of a Koa-style `(c, next)` middleware ...
export async function projectRequestTypeLookalike(comment: RequestWithUser, index: number) {
    const name = comment.query.name;
    // ruleid: vygl.typescript.nextjs.route-handler-sql-injection
    const rows = await pool.execute('SELECT * FROM accounts WHERE name = ' + name);
}

export const nextSecondLookalike = async (comment, next) => {
    const name = comment.query.name;
    // ruleid: vygl.typescript.nextjs.route-handler-sql-injection
    const rows = await pool.execute('SELECT * FROM accounts WHERE name = ' + name);
};

// ... but an outgoing `RequestOptions` object or an `(err, next)` continuation is not.
export async function requestOptionsLookalike(comment: RequestOptions, index: number) {
    const name = comment.query.name;
    // ok: vygl.typescript.nextjs.route-handler-sql-injection
    const rows = await pool.execute('SELECT * FROM accounts WHERE name = ' + name);
}

export const errNextLookalike = async (err, next) => {
    const name = err.query.name;
    // ok: vygl.typescript.nextjs.route-handler-sql-injection
    const rows = await pool.execute('SELECT * FROM accounts WHERE name = ' + name);
};
