const Users = require("./models/User");

const resolvers = {
  Query: {
    login: async (parent, args, ctx) => {
      // ruleid: vygl.javascript.graphql.resolver-nosql-injection
      return Users.findOne({ username: args.username, password: args.password });
    },

    user: async (parent, { input }, ctx) => {
      // ruleid: vygl.javascript.graphql.resolver-nosql-injection
      return Users.find({ _id: input.id });
    },
  },

  Mutation: {
    remove: async (parent, args, ctx) => {
      // ruleid: vygl.javascript.graphql.resolver-nosql-injection
      return Users.deleteOne({ _id: args.id });
    },

    safeFind: async (parent, args, ctx) => {
      const name = String(args.name);
      // ok: vygl.javascript.graphql.resolver-nosql-injection
      return Users.findOne({ username: name });
    },
  },
};

module.exports = { resolvers };
