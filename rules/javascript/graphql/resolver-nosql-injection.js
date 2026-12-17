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

// --- precision audit ---
// A local variable or parameter that is merely NAMED `args` / `input` is not
// GraphQL resolver input (argv arrays, tokenizer state, DOM inputs ...).
function runTool(cmd, args) {
  // ok: vygl.javascript.graphql.resolver-nosql-injection
  return Users.findOne({ name: args });
}
function fromLocal(row) {
  const input = row.cells;
  // ok: vygl.javascript.graphql.resolver-nosql-injection
  return Users.findOne({ name: input.value });
}

const moreResolvers = {
  Query: {
    firstSelected: (parent, args, ctx) => {
      // Array.prototype.find with a callback: no query document is built
      // ok: vygl.javascript.graphql.resolver-nosql-injection
      return args.items.find((it) => it.selected);
    },
    findAction: (parent, args, ctx) => {
      // ok: vygl.javascript.graphql.resolver-nosql-injection
      return ACTIONS.find((a) => a.code === args.code);
    },
  },
};

// --- review pass 2: field resolvers whose parent is named after its type ---
const reviewResolvers2 = {
  User: {
    viaDestructured: (user, { target }, ctx) => {
      // ruleid: vygl.javascript.graphql.resolver-nosql-injection
      return Users.find(target);
    },
    viaArgs: (user, args) => {
      // ruleid: vygl.javascript.graphql.resolver-nosql-injection
      return Users.find(args.target);
    },
  },
};
// a lower-case handler table is not a resolver map
const reviewToolHandlers = {
  run: (cmd, args) => {
    // ok: vygl.javascript.graphql.resolver-nosql-injection
    return Users.find(args);
  },
};

// --- review pass 3: graphql-js rootValue object - root-level resolvers take the client
// arguments as their FIRST parameter ---
const reviewRoot = {
  viaRootArgs: (args) => {
    // ruleid: vygl.javascript.graphql.resolver-nosql-injection
    return Users.find(args.target);
  },
  viaRootDestructured({ target }, context) {
    // ruleid: vygl.javascript.graphql.resolver-nosql-injection
    return Users.find(target);
  },
};
app.use("/graphql", graphqlHTTP({ schema, rootValue: reviewRoot }));

// an object of one-parameter functions that is never used as a rootValue is not a resolver set
const reviewCommands = {
  run: (args) => {
    // ok: vygl.javascript.graphql.resolver-nosql-injection
    return Users.find(args.target);
  },
};
