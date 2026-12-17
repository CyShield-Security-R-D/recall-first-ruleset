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
