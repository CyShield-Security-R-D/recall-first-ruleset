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
