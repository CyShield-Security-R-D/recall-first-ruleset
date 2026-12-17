import { sql } from 'drizzle-orm';

declare const db: any;

// ---- TRUE POSITIVES ----

export async function bad1(req: any, res: any) {
  const name = req.body.name;
  // ruleid: vygl.typescript.drizzle.sql-raw-injection
  return db.execute(sql.raw("SELECT * FROM users WHERE name = '" + name + "'"));
}

export async function bad2(req: any, res: any) {
  const filter = req.query.filter;
  // ruleid: vygl.typescript.drizzle.sql-raw-injection
  return db.all(sql.raw(`SELECT * FROM products WHERE ${filter}`));
}

export async function bad3(req: any, res: any) {
  const col = req.query.sortBy;
  // ruleid: vygl.typescript.drizzle.sql-raw-injection
  const fragment = sql.raw(col);
  return db.execute(fragment);
}

// ---- TRUE NEGATIVES ----

export async function ok1(req: any, res: any) {
  // ok: vygl.typescript.drizzle.sql-raw-injection
  const id = Number(req.query.id);
  return db.execute(sql`SELECT * FROM users WHERE id = ${id}`);
}

export async function ok2() {
  // ok: vygl.typescript.drizzle.sql-raw-injection
  return db.execute(sql.raw("SELECT COUNT(*) FROM users"));
}

// ---- ANCHORED-SOURCE REGRESSIONS ----

declare const cfg: any;

// Source-shaped member on a non-request object outside any handler: the old
// unanchored rule treated `cfg.query.region` as tainted request data.
export async function okNotARequest() {
  // ok: vygl.typescript.drizzle.sql-raw-injection
  return db.execute(sql.raw("SELECT * FROM t WHERE region = '" + cfg.query.region + "'"));
}

// Array/iterator callback: an element that merely has `.body`/`.query`/`.params`
// field is not an HTTP request (the handler anchor is name-bound, not arity-bound).
export function iteratorCallbackLookalike(comments: any[]) {
  return comments.map((comment, index) => {
    const name = comment.body.name;
    // ok: vygl.typescript.drizzle.sql-raw-injection
    return db.execute(sql.raw("SELECT * FROM users WHERE name = '" + name + "'"));
  });
}

// A callback registered inline on a router verb is a request handler whatever its
// parameters are called.
declare const lookalikeRouter: any;
lookalikeRouter.post('/lookalike', (comment, index) => {
    const name = comment.body.name;
    // ruleid: vygl.typescript.drizzle.sql-raw-injection
    return db.execute(sql.raw("SELECT * FROM users WHERE name = '" + name + "'"));
});

declare const publicProcedure: any;
declare const actions: { name: string; args: { column: string } }[];

// GraphQL resolver arguments and tRPC procedure input are request data.
export const resolvers = {
  Query: {
    users: async (_parent: unknown, args: { orderBy: string }) => {
      // ruleid: vygl.typescript.drizzle.sql-raw-injection
      return db.execute(sql`SELECT * FROM users ORDER BY ${sql.raw(args.orderBy)}`);
    },
    posts: async (_parent: unknown, { input }: { input: { sort: string } }) => {
      // ruleid: vygl.typescript.drizzle.sql-raw-injection
      return db.execute(sql`SELECT * FROM posts ORDER BY ${sql.raw(input.sort)}`);
    },
  },
};

export const mutations = {
  async renameColumn(_parent: unknown, { input }: { input: { column: string } }) {
    // ruleid: vygl.typescript.drizzle.sql-raw-injection
    return db.execute(sql`ALTER TABLE t RENAME COLUMN a TO ${sql.raw(input.column)}`);
  },
};

export const listRouter = publicProcedure.query(async ({ input }: { input: { sort: string } }) => {
  // ruleid: vygl.typescript.drizzle.sql-raw-injection
  return db.execute(sql`SELECT * FROM items ORDER BY ${sql.raw(input.sort)}`);
});

// A local variable that merely happens to be called `args` / `input` is not request data.
export async function replayAction(name: string) {
  const args = actions.find((a) => a.name === name)!.args;
  // ok: vygl.typescript.drizzle.sql-raw-injection
  await db.execute(sql`SELECT ${sql.raw(args.column)} FROM audit`);
  const input = { column: 'id' };
  // ok: vygl.typescript.drizzle.sql-raw-injection
  await db.execute(sql`SELECT ${sql.raw(input.column)} FROM audit`);
}

// TypeScript: a first parameter typed as an HTTP request is a request whatever it
// is called; a parameter of an unrelated type is not.
export async function typedRequestLookalike(comment: Request, index: Response) {
    const name = comment.body.name;
    // ruleid: vygl.typescript.drizzle.sql-raw-injection
    return db.execute(sql.raw("SELECT * FROM users WHERE name = '" + name + "'"));
}

export async function typedOtherLookalike(comment: ReviewComment, index: number) {
    const name = comment.body.name;
    // ok: vygl.typescript.drizzle.sql-raw-injection
    return db.execute(sql.raw("SELECT * FROM users WHERE name = '" + name + "'"));
}

// A handler is also recognised by a conventional response parameter name, an Express
// `next` parameter, a handler-typed binding, or a wrapper passed to a router verb.
export async function resNamedLookalike(comment, res) {
    const name = comment.body.name;
    // ruleid: vygl.typescript.drizzle.sql-raw-injection
    return db.execute(sql.raw("SELECT * FROM users WHERE name = '" + name + "'"));
}

export const nextNamedLookalike = async (comment, index, next) => {
    const name = comment.body.name;
    // ruleid: vygl.typescript.drizzle.sql-raw-injection
    return db.execute(sql.raw("SELECT * FROM users WHERE name = '" + name + "'"));
};

export const handlerTypedLookalike: RequestHandler = async (comment, index) => {
    const name = comment.body.name;
    // ruleid: vygl.typescript.drizzle.sql-raw-injection
    return db.execute(sql.raw("SELECT * FROM users WHERE name = '" + name + "'"));
};

lookalikeRouter.get('/wrapped', asyncWrap(async (comment, index) => {
    const name = comment.body.name;
    // ruleid: vygl.typescript.drizzle.sql-raw-injection
    return db.execute(sql.raw("SELECT * FROM users WHERE name = '" + name + "'"));
}));

// ... but a two-parameter function of an unrelated type, or an (err, res) client
// callback, is not a request handler.
export const comparatorTypedLookalike: Comparator = (comment, index) => {
    const name = comment.body.name;
    // ok: vygl.typescript.drizzle.sql-raw-injection
    return db.execute(sql.raw("SELECT * FROM users WHERE name = '" + name + "'"));
};

// Resolver arguments bound by a NestJS GraphQL decorator, a tRPC procedure that
// destructures `input` in its body, and a server action taking `input`.
declare const Args: any;
declare const publicProcedure: any;
export class PostsResolver {
  async list(@Args('filter') filter: { sort: string }) {
    // ruleid: vygl.typescript.drizzle.sql-raw-injection
    return db.execute(sql.raw("select * from posts order by " + filter.sort));
  }
}

export const byIdProcedure = publicProcedure.query(async (opts) => {
  const { input } = opts;
  // ruleid: vygl.typescript.drizzle.sql-raw-injection
  return db.execute(sql.raw("select * from posts where id = " + input.id));
});

export async function deletePostAction(input: { id: string }) {
  // ruleid: vygl.typescript.drizzle.sql-raw-injection
  return db.execute(sql.raw("delete from posts where id = " + input.id));
}

// A local called `input` that is not a parameter of the enclosing function is not
// caller-supplied.
export async function rebuildIndex() {
  const input = loadIndexConfig();
  // ok: vygl.typescript.drizzle.sql-raw-injection
  return db.execute(sql.raw("reindex table " + input.table));
}

// A project request type (`RequestWithUser`, `TypedRequestBody<T>`) is an HTTP request as
// well, and so is the first parameter of a Koa-style `(c, next)` middleware ...
export async function projectRequestTypeLookalike(comment: RequestWithUser, index: number) {
    const name = comment.body.name;
    // ruleid: vygl.typescript.drizzle.sql-raw-injection
    return db.execute(sql.raw("SELECT * FROM users WHERE name = '" + name + "'"));
}

export const nextSecondLookalike = async (comment, next) => {
    const name = comment.body.name;
    // ruleid: vygl.typescript.drizzle.sql-raw-injection
    return db.execute(sql.raw("SELECT * FROM users WHERE name = '" + name + "'"));
};

// ... but an outgoing `RequestOptions` object or an `(err, next)` continuation is not.
export async function requestOptionsLookalike(comment: RequestOptions, index: number) {
    const name = comment.body.name;
    // ok: vygl.typescript.drizzle.sql-raw-injection
    return db.execute(sql.raw("SELECT * FROM users WHERE name = '" + name + "'"));
}

export const errNextLookalike = async (err, next) => {
    const name = err.body.name;
    // ok: vygl.typescript.drizzle.sql-raw-injection
    return db.execute(sql.raw("SELECT * FROM users WHERE name = '" + name + "'"));
};
