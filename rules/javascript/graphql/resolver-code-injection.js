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
