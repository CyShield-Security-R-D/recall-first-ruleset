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

// --- precision audit ---
// A local variable or parameter that is merely NAMED `args` / `input` is not
// GraphQL resolver input (argv arrays, tokenizer state, DOM inputs ...).
function runTool(cmd, args) {
  // ok: vygl.javascript.graphql.resolver-prototype-pollution
  return _.merge({}, args);
}
function fromLocal(row) {
  const input = row.cells;
  // ok: vygl.javascript.graphql.resolver-prototype-pollution
  return _.merge({}, input.value);
}

// --- review pass 2: field resolvers whose parent is named after its type ---
const reviewResolvers2 = {
  User: {
    viaDestructured: (user, { target }, ctx) => {
      // ruleid: vygl.javascript.graphql.resolver-prototype-pollution
      return _.merge({}, target);
    },
    viaArgs: (user, args) => {
      // ruleid: vygl.javascript.graphql.resolver-prototype-pollution
      return _.merge({}, args.target);
    },
  },
};
// a lower-case handler table is not a resolver map
const reviewToolHandlers = {
  run: (cmd, args) => {
    // ok: vygl.javascript.graphql.resolver-prototype-pollution
    return _.merge({}, args);
  },
};

// --- review pass 3: graphql-js rootValue object - root-level resolvers take the client
// arguments as their FIRST parameter ---
const reviewRoot = {
  viaRootArgs: (args) => {
    // ruleid: vygl.javascript.graphql.resolver-prototype-pollution
    return _.merge({}, args.target);
  },
  viaRootDestructured({ target }, context) {
    // ruleid: vygl.javascript.graphql.resolver-prototype-pollution
    return _.merge({}, target);
  },
};
app.use("/graphql", graphqlHTTP({ schema, rootValue: reviewRoot }));

// an object of one-parameter functions that is never used as a rootValue is not a resolver set
const reviewCommands = {
  run: (args) => {
    // ok: vygl.javascript.graphql.resolver-prototype-pollution
    return _.merge({}, args.target);
  },
};
