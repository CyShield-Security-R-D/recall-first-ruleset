const { Pool } = require("pg");
const pool = new Pool();

const resolvers = {
  Query: {
    user: (parent, args, ctx) => {
      // ruleid: vygl.javascript.graphql.resolver-sql-injection
      return pool.query(`SELECT * FROM users WHERE id = '${args.id}'`);
    },

    search: function (parent, args, ctx) {
      // ruleid: vygl.javascript.graphql.resolver-sql-injection
      return pool.query("SELECT * FROM posts WHERE title LIKE '%" + args.q + "%'");
    },

    raw: (parent, args, ctx) => {
      // ruleid: vygl.javascript.graphql.resolver-sql-injection
      return knex.raw("SELECT * FROM t WHERE c = " + args.c);
    },

    unsafe: (parent, args, ctx) => {
      // ruleid: vygl.javascript.graphql.resolver-sql-injection
      return prisma.$queryRawUnsafe("SELECT * FROM t WHERE c = " + args.c);
    },

    nested: (parent, { input }, ctx) => {
      // ruleid: vygl.javascript.graphql.resolver-sql-injection
      return pool.query(`SELECT * FROM users WHERE name = '${input.name}'`);
    },

    whereRaw: (parent, args, ctx) => {
      // ruleid: vygl.javascript.graphql.resolver-sql-injection
      return knex("t").whereRaw("name = '" + args.name + "'");
    },

    orderByRaw: (parent, args, ctx) => {
      // ruleid: vygl.javascript.graphql.resolver-sql-injection
      return knex("t").orderByRaw(args.sort);
    },

    execUnsafe: (parent, args, ctx) => {
      // ruleid: vygl.javascript.graphql.resolver-sql-injection
      return prisma.$executeRawUnsafe("DELETE FROM t WHERE id = " + args.id);
    },

    count: (parent, args) => {
      // ok: vygl.javascript.graphql.resolver-sql-injection
      return pool.query(`SELECT * FROM posts LIMIT ${parseInt(args.limit)}`);
    },

    byId: (parent, args, ctx) => {
      // ok: vygl.javascript.graphql.resolver-sql-injection
      return pool.query("SELECT * FROM users WHERE id = $1", [args.id]);
    },
  },
};

module.exports = { resolvers };

// --- precision audit ---
// A local variable or parameter that is merely NAMED `args` / `input` is not
// GraphQL resolver input (argv arrays, tokenizer state, DOM inputs ...).
function runTool(cmd, args) {
  // ok: vygl.javascript.graphql.resolver-sql-injection
  return pool.query("SELECT * FROM t WHERE c = " + args);
}
function fromLocal(row) {
  const input = row.cells;
  // ok: vygl.javascript.graphql.resolver-sql-injection
  return pool.query("SELECT * FROM t WHERE c = " + input.value);
}

const moreResolvers = {
  Query: {
    cached: (parent, args, ctx) => {
      // Map / cache lookups share the method name `get` with sqlite
      // ok: vygl.javascript.graphql.resolver-sql-injection
      return ctx.cache.get(args.id);
    },
    matched: (parent, args, ctx) => {
      // ok: vygl.javascript.graphql.resolver-sql-injection
      return SLUG_RE.exec(args.slug);
    },
    upstream: (parent, args, ctx) => {
      // an operation object is not a SQL string
      // ok: vygl.javascript.graphql.resolver-sql-injection
      return ctx.gateway.query({ query: USER_QUERY, variables: { id: args.id } });
    },
    sqliteRow: (parent, args, ctx) => {
      // ruleid: vygl.javascript.graphql.resolver-sql-injection
      return ctx.db.get("SELECT * FROM t WHERE id = " + args.id);
    },
  },
};

// --- review pass 2: field resolvers whose parent is named after its type, destructured
// arguments, and the query-config object form ---
const reviewResolvers2 = {
  User: {
    posts: (user, { orderBy }, { db }) => {
      // ruleid: vygl.javascript.graphql.resolver-sql-injection
      return db.query(`SELECT * FROM posts WHERE author = 1 ORDER BY ${orderBy}`);
    },
    drafts: (user, args) => {
      // ruleid: vygl.javascript.graphql.resolver-sql-injection
      return pool.query("SELECT * FROM drafts ORDER BY " + args.orderBy);
    },
    byConfig: (_, args) => {
      // ruleid: vygl.javascript.graphql.resolver-sql-injection
      return pool.query({ text: "SELECT * FROM t WHERE id = " + args.id });
    },
    byConfigFixed: (_, args) => {
      // ok: vygl.javascript.graphql.resolver-sql-injection
      return pool.query({ text: "SELECT * FROM t WHERE id = $1", values: [args.id] });
    },
  },
};
// a lower-case handler table is not a resolver map
const reviewToolHandlers = {
  run: (cmd, args) => {
    // ok: vygl.javascript.graphql.resolver-sql-injection
    return pool.query("SELECT * FROM t WHERE c = " + args);
  },
};

// --- review pass 3: graphql-js rootValue object - root-level resolvers take the client
// arguments as their FIRST parameter ---
const reviewRoot = {
  viaRootArgs: (args) => {
    // ruleid: vygl.javascript.graphql.resolver-sql-injection
    return pool.query("SELECT * FROM drafts ORDER BY " + args.target);
  },
  viaRootDestructured({ target }, context) {
    // ruleid: vygl.javascript.graphql.resolver-sql-injection
    return pool.query("SELECT * FROM drafts ORDER BY " + target);
  },
};
app.use("/graphql", graphqlHTTP({ schema, rootValue: reviewRoot }));

// an object of one-parameter functions that is never used as a rootValue is not a resolver set
const reviewCommands = {
  run: (args) => {
    // ok: vygl.javascript.graphql.resolver-sql-injection
    return pool.query("SELECT * FROM drafts ORDER BY " + args.target);
  },
};
