const _ = require("lodash");

const defaults = { role: "user", theme: "light" };

const resolvers = {
  Mutation: {
    updateSettings: (parent, args, ctx) => {
      const target = {};
      // ruleid: vygl.javascript.graphql.resolver-prototype-pollution
      return _.merge(target, args.settings);
    },

    patchProfile: (parent, { input }, ctx) => {
      // ruleid: vygl.javascript.graphql.resolver-prototype-pollution
      return Object.assign(defaults, input.profile);
    },

    safeUpdate: (parent, args, ctx) => {
      const name = String(args.name);
      const out = Object.create(null);
      // ok: vygl.javascript.graphql.resolver-prototype-pollution
      out.name = name;
      return out;
    },
  },
};

module.exports = { resolvers };
