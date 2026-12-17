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

// --- precision audit ---
// A local variable or parameter that is merely NAMED `args` / `input` is not
// GraphQL resolver input (argv arrays, tokenizer state, DOM inputs ...).
function runTool(cmd, args) {
  // ok: vygl.javascript.graphql.resolver-path-traversal
  return fs.readFileSync(args);
}
function fromLocal(row) {
  const input = row.cells;
  // ok: vygl.javascript.graphql.resolver-path-traversal
  return fs.readFileSync(input.value);
}

const moreResolvers = {
  Mutation: {
    saveNote: (parent, args, ctx) => {
      // tainted DATA written to a fixed path is not path traversal
      // ok: vygl.javascript.graphql.resolver-path-traversal
      fs.writeFileSync(path.join(BASE, "note.txt"), args.text);
      return true;
    },
    guarded: (parent, args, ctx) => {
      const full = path.resolve(BASE, args.name);
      if (!full.startsWith(BASE + path.sep)) {
        throw new Error("outside base");
      }
      // ok: vygl.javascript.graphql.resolver-path-traversal
      return fs.readFileSync(full, "utf8");
    },
    unguarded: (parent, args, ctx) => {
      const full = path.resolve(BASE, args.name);
      // ruleid: vygl.javascript.graphql.resolver-path-traversal
      return fs.readFileSync(full, "utf8");
    },
  },
};

// a project helper named for the containment it performs is trusted; one
// whose name says it is NOT safe (unsafe*, insecure*) is not
const helperResolvers = {
  Query: {
    viaHelper: (parent, args, ctx) => {
      // ok: vygl.javascript.graphql.resolver-path-traversal
      return fs.readFileSync(resolveWithinDir(BASE, args.name), "utf8");
    },
    viaUnsafeHelper: (parent, args, ctx) => {
      // ruleid: vygl.javascript.graphql.resolver-path-traversal
      return fs.readFileSync(toUnsafeFilePath(BASE, args.name), "utf8");
    },
  },
};

// --- review pass: guards that do not contain ---
const reviewResolvers = {
  Query: {
    rawPrefix: (parent, args, ctx) => {
      const name = args.name;
      // a prefix check on the raw argument is not containment
      if (!name.startsWith("report_")) throw new Error("bad name");
      // ruleid: vygl.javascript.graphql.resolver-path-traversal
      return fs.readFileSync(path.join(BASE, name), "utf8");
    },
    matchAnything: (parent, args, ctx) => {
      const name = args.name;
      // anchored, but `.+` validates nothing
      if (!/^.+$/.test(name)) throw new Error("bad name");
      // ruleid: vygl.javascript.graphql.resolver-path-traversal
      return fs.readFileSync(path.join(BASE, name), "utf8");
    },
    allowListed: (parent, args, ctx) => {
      const name = args.name;
      if (!/^[A-Za-z0-9_-]+$/.test(name)) throw new Error("bad name");
      // ok: vygl.javascript.graphql.resolver-path-traversal
      return fs.readFileSync(path.join(BASE, name), "utf8");
    },
  },
};

// --- review pass 2: field resolvers whose parent is named after its type ---
const reviewResolvers2 = {
  User: {
    viaDestructured: (user, { target }, ctx) => {
      // ruleid: vygl.javascript.graphql.resolver-path-traversal
      return fs.readFileSync(target);
    },
    viaArgs: (user, args) => {
      // ruleid: vygl.javascript.graphql.resolver-path-traversal
      return fs.readFileSync(args.target);
    },
  },
};
// a lower-case handler table is not a resolver map
const reviewToolHandlers = {
  run: (cmd, args) => {
    // ok: vygl.javascript.graphql.resolver-path-traversal
    return fs.readFileSync(args);
  },
};

// --- review pass 2: a dot-dot check does not stop an absolute path; it is a guard only
// where the value is then appended under a base with path.join ---
const reviewGuardResolvers = {
  Query: {
    dotdotThenResolve: (parent, args, ctx) => {
      const name = args.name;
      if (name.includes("..")) throw new Error("bad name");
      // path.resolve lets an absolute segment replace the base
      // ruleid: vygl.javascript.graphql.resolver-path-traversal
      return fs.readFileSync(path.resolve(BASE, name), "utf8");
    },
    dotdotThenJoin: (parent, args, ctx) => {
      const name = args.name;
      if (name.includes("..")) throw new Error("bad name");
      // ok: vygl.javascript.graphql.resolver-path-traversal
      return fs.readFileSync(path.join(BASE, name), "utf8");
    },
  },
};

// --- review pass 3: a prefix check against a bare separator holds for every absolute
// path, so it contains nothing (safe twin: the `guarded` case above, checked against the base directory) ---
const reviewResolvers3 = {
  Query: {
    trivialPrefix: (parent, args, ctx) => {
      const full = path.normalize(args.name);
      if (!full.startsWith("/")) throw new Error("bad name");
      // ruleid: vygl.javascript.graphql.resolver-path-traversal
      return fs.readFileSync(full, "utf8");
    },
  },
};

// --- review pass 3: graphql-js rootValue object - root-level resolvers take the client
// arguments as their FIRST parameter ---
const reviewRoot = {
  viaRootArgs: (args) => {
    // ruleid: vygl.javascript.graphql.resolver-path-traversal
    return fs.readFileSync(args.target);
  },
  viaRootDestructured({ target }, context) {
    // ruleid: vygl.javascript.graphql.resolver-path-traversal
    return fs.readFileSync(target);
  },
};
app.use("/graphql", graphqlHTTP({ schema, rootValue: reviewRoot }));

// an object of one-parameter functions that is never used as a rootValue is not a resolver set
const reviewCommands = {
  run: (args) => {
    // ok: vygl.javascript.graphql.resolver-path-traversal
    return fs.readFileSync(args.target);
  },
};
