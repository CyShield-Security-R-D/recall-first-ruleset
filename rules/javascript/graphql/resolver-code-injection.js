const vm = require("vm");

const HANDLERS = {
  add: (a, b) => a + b,
  sub: (a, b) => a - b,
};

const resolvers = {
  Query: {
    compute: (parent, args, ctx) => {
      // ruleid: vygl.javascript.graphql.resolver-code-injection
      return eval(args.expr);
    },

    run: (parent, { input }, ctx) => {
      // ruleid: vygl.javascript.graphql.resolver-code-injection
      const fn = new Function("ctx", input.body);
      return fn(ctx);
    },

    sandbox: (parent, args, ctx) => {
      // ruleid: vygl.javascript.graphql.resolver-code-injection
      return vm.runInNewContext(args.script);
    },

    safeCompute: (parent, args, ctx) => {
      const op = HANDLERS[args.op];
      // ok: vygl.javascript.graphql.resolver-code-injection
      return op ? op(1, 2) : null;
    },
  },
};

module.exports = { resolvers };

// --- precision audit ---
// A local variable or parameter that is merely NAMED `args` / `input` is not
// GraphQL resolver input (argv arrays, tokenizer state, DOM inputs ...).
function runTool(cmd, args) {
  // ok: vygl.javascript.graphql.resolver-code-injection
  return eval(args);
}
function fromLocal(row) {
  const input = row.cells;
  // ok: vygl.javascript.graphql.resolver-code-injection
  return eval(input.value);
}

// --- review pass 2: field resolvers whose parent is named after its type ---
const reviewResolvers2 = {
  User: {
    viaDestructured: (user, { target }, ctx) => {
      // ruleid: vygl.javascript.graphql.resolver-code-injection
      return eval(target);
    },
    viaArgs: (user, args) => {
      // ruleid: vygl.javascript.graphql.resolver-code-injection
      return eval(args.target);
    },
  },
};
// a lower-case handler table is not a resolver map
const reviewToolHandlers = {
  run: (cmd, args) => {
    // ok: vygl.javascript.graphql.resolver-code-injection
    return eval(args);
  },
};

// --- review pass 3: graphql-js rootValue object - root-level resolvers take the client
// arguments as their FIRST parameter ---
const reviewRoot = {
  viaRootArgs: (args) => {
    // ruleid: vygl.javascript.graphql.resolver-code-injection
    return eval(args.target);
  },
  viaRootDestructured({ target }, context) {
    // ruleid: vygl.javascript.graphql.resolver-code-injection
    return eval(target);
  },
};
app.use("/graphql", graphqlHTTP({ schema, rootValue: reviewRoot }));

// an object of one-parameter functions that is never used as a rootValue is not a resolver set
const reviewCommands = {
  run: (args) => {
    // ok: vygl.javascript.graphql.resolver-code-injection
    return eval(args.target);
  },
};
