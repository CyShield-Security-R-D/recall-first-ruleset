const Users = require("./models/User");
const { ForbiddenError } = require("@apollo/server");

const resolvers = {
  Query: {
    allUsers(parent, args, ctx) {
      // ruleid: vygl.javascript.graphql.missing-field-auth
      return Users.find({});
    },

    safeUsers(parent, args, ctx) {
      if (!ctx.user) throw new ForbiddenError("nope");
      // ok: vygl.javascript.graphql.missing-field-auth
      return Users.find({});
    },
  },

  Mutation: {
    removeUser(parent, args, ctx) {
      // ruleid: vygl.javascript.graphql.missing-field-auth
      return Users.deleteOne({ _id: args.id });
    },

    safeRemove(parent, args, ctx) {
      if (!ctx.user.isAdmin) throw new ForbiddenError("nope");
      // ok: vygl.javascript.graphql.missing-field-auth
      return Users.deleteOne({ _id: args.id });
    },
  },
};

module.exports = { resolvers };
