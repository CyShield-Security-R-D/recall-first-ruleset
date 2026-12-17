const fs = require("fs");
const path = require("path");

const BASE = "/srv/files";

const resolvers = {
  Query: {
    // --- readFileSync ---
    fileContents: (parent, args, ctx) => {
      // ruleid: vygl.javascript.graphql.resolver-path-traversal
      return fs.readFileSync(args.name, "utf8");
    },

    // --- createReadStream ---
    download: (parent, { input }, ctx) => {
      // ruleid: vygl.javascript.graphql.resolver-path-traversal
      return fs.createReadStream(path.join(BASE, input.path));
    },

    // --- writeFile ---
    saveFile: (parent, args, ctx) => {
      // ruleid: vygl.javascript.graphql.resolver-path-traversal
      fs.writeFileSync(path.join(BASE, args.filename), args.content);
    },

    // --- readdir ---
    listDir: (parent, args, ctx) => {
      // ruleid: vygl.javascript.graphql.resolver-path-traversal
      return fs.readdirSync(path.join(BASE, args.directory));
    },

    // --- unlink ---
    deleteFile: (parent, args, ctx) => {
      // ruleid: vygl.javascript.graphql.resolver-path-traversal
      fs.unlinkSync(path.join(BASE, args.target));
    },

    // --- fs.promises.readFile ---
    asyncRead: async (parent, args, ctx) => {
      // ruleid: vygl.javascript.graphql.resolver-path-traversal
      return await fs.promises.readFile(path.join(BASE, args.name), "utf8");
    },

    // --- stat ---
    fileInfo: (parent, args, ctx) => {
      // ruleid: vygl.javascript.graphql.resolver-path-traversal
      return fs.statSync(path.join(BASE, args.path));
    },

    // --- res.sendFile via context ---
    serveFile: (parent, args, { res }) => {
      // ruleid: vygl.javascript.graphql.resolver-path-traversal
      res.sendFile(path.join(BASE, args.filename));
    },

    // --- safe: constant path ---
    safeFile: (parent, args, ctx) => {
      const resolved = path.resolve(BASE, "report.txt");
      // ok: vygl.javascript.graphql.resolver-path-traversal
      return fs.readFileSync(resolved, "utf8");
    },

    // --- safe: path.basename sanitizer ---
    safeDownload: (parent, args, ctx) => {
      const name = path.basename(args.name);
      // ok: vygl.javascript.graphql.resolver-path-traversal
      return fs.readFileSync(path.join(BASE, name), "utf8");
    },
  },
};

module.exports = { resolvers };
