const axios = require("axios");
const fetch = require("node-fetch");
const got = require("got");
const superagent = require("superagent");
const undici = require("undici");

const ALLOWED = new Set(["https://api.internal.example.com"]);

const resolvers = {
  Query: {
    // axios.get from resolver args
    preview: async (parent, args, ctx) => {
      // ruleid: vygl.javascript.graphql.resolver-ssrf
      const res = await axios.get(args.url);
      return res.data;
    },

    // fetch from nested input
    proxy: async (parent, { input }, ctx) => {
      // ruleid: vygl.javascript.graphql.resolver-ssrf
      return fetch(input.endpoint);
    },

    // got.post from args
    gotProxy: async (parent, args, ctx) => {
      // ruleid: vygl.javascript.graphql.resolver-ssrf
      const r = await got.post(args.target);
      return r.body;
    },

    // superagent from input field
    sagentProxy: async (parent, { input }, ctx) => {
      // ruleid: vygl.javascript.graphql.resolver-ssrf
      const r = await superagent.get(input.webhookUrl);
      return r.body;
    },

    // undici from args
    undiciProxy: async (parent, args, ctx) => {
      // ruleid: vygl.javascript.graphql.resolver-ssrf
      const { body } = await undici.request(args.endpoint);
      return body.text();
    },

    // anchored $CTX source: context-carried request data reaches an outbound fetch
    ctxProxy: async (parent, args, ctx) => {
      // ruleid: vygl.javascript.graphql.resolver-ssrf
      return axios.get(ctx.request.targetUrl);
    },

    safePreview: async (parent, args, ctx) => {
      if (!ALLOWED.has("https://api.internal.example.com")) throw new Error("no");
      // ok: vygl.javascript.graphql.resolver-ssrf
      return axios.get("https://api.internal.example.com/data");
    },

    // .request read on a non-context object (not the resolver's ctx param)
    cfgProxy: async (parent, args, ctx) => {
      const cfg = loadConfig();
      // ok: vygl.javascript.graphql.resolver-ssrf
      return axios.get(cfg.request.targetUrl);
    },

    // URL validated against an allowlist before fetching (sanitizer)
    safeProxy: async (parent, args, ctx) => {
      const url = validateUrl(args.url);
      // ok: vygl.javascript.graphql.resolver-ssrf
      return axios.get(url);
    },
  },
};

module.exports = { resolvers };

// --- precision audit ---
// A local variable or parameter that is merely NAMED `args` / `input` is not
// GraphQL resolver input (argv arrays, tokenizer state, DOM inputs ...).
function runTool(cmd, args) {
  // ok: vygl.javascript.graphql.resolver-ssrf
  return fetch(args);
}
function fromLocal(row) {
  const input = row.cells;
  // ok: vygl.javascript.graphql.resolver-ssrf
  return fetch(input.value);
}

const moreResolvers = {
  Mutation: {
    notify: async (parent, args, ctx) => {
      // tainted BODY posted to a fixed URL is not SSRF
      // ok: vygl.javascript.graphql.resolver-ssrf
      return axios.post(HOOK_BASE + "/notify", { text: args.text });
    },
    notify2: async (parent, args, ctx) => {
      // ok: vygl.javascript.graphql.resolver-ssrf
      return axios.request({ url: HOOK_BASE + "/notify", method: "post", data: args.payload });
    },
    fetchAny: async (parent, args, ctx) => {
      // ruleid: vygl.javascript.graphql.resolver-ssrf
      return axios.request({ url: args.target, method: "get" });
    },
  },
};

// --- review pass 2: field resolvers whose parent is named after its type ---
const reviewResolvers2 = {
  User: {
    viaDestructured: (user, { target }, ctx) => {
      // ruleid: vygl.javascript.graphql.resolver-ssrf
      return axios.get(target);
    },
    viaArgs: (user, args) => {
      // ruleid: vygl.javascript.graphql.resolver-ssrf
      return axios.get(args.target);
    },
  },
};
// a lower-case handler table is not a resolver map
const reviewToolHandlers = {
  run: (cmd, args) => {
    // ok: vygl.javascript.graphql.resolver-ssrf
    return axios.get(args);
  },
};

// --- review pass 3: graphql-js rootValue object - root-level resolvers take the client
// arguments as their FIRST parameter ---
const reviewRoot = {
  viaRootArgs: (args) => {
    // ruleid: vygl.javascript.graphql.resolver-ssrf
    return axios.get(args.target);
  },
  viaRootDestructured({ target }, context) {
    // ruleid: vygl.javascript.graphql.resolver-ssrf
    return axios.get(target);
  },
};
app.use("/graphql", graphqlHTTP({ schema, rootValue: reviewRoot }));

// an object of one-parameter functions that is never used as a rootValue is not a resolver set
const reviewCommands = {
  run: (args) => {
    // ok: vygl.javascript.graphql.resolver-ssrf
    return axios.get(args.target);
  },
};
