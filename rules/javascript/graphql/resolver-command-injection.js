const cp = require("child_process");
const { exec, execSync, spawn, spawnSync, execFile, execFileSync, fork } = require("child_process");

const resolvers = {
  Mutation: {
    // ---- always-shell sinks ----

    ping: (parent, args, ctx) => {
      // ruleid: vygl.javascript.graphql.resolver-command-injection
      return cp.exec("ping -c 1 " + args.host);
    },

    make: (parent, args, ctx) => {
      // ruleid: vygl.javascript.graphql.resolver-command-injection
      return cp.execSync(`make ${args.target}`);
    },

    directExec: (parent, args, ctx) => {
      // ruleid: vygl.javascript.graphql.resolver-command-injection
      return exec("ls " + args.path);
    },

    directExecSync: (parent, args, ctx) => {
      // ruleid: vygl.javascript.graphql.resolver-command-injection
      return execSync(`cat ${args.file}`);
    },

    // ---- spawn/spawnSync with shell:true ----

    convert: (parent, { input }, ctx) => {
      // ruleid: vygl.javascript.graphql.resolver-command-injection
      cp.spawn("convert", [input.file], { shell: true });
    },

    listDir: (parent, args, ctx) => {
      // ruleid: vygl.javascript.graphql.resolver-command-injection
      spawnSync("ls " + args.dir, [], { shell: true });
    },

    // ---- execFile with shell:true ----

    runScript: (parent, args, ctx) => {
      // ruleid: vygl.javascript.graphql.resolver-command-injection
      execFile("bash", ["-c", args.script], { shell: true });
    },

    // ---- fork with tainted module path ----

    launchWorker: (parent, args, ctx) => {
      // ruleid: vygl.javascript.graphql.resolver-command-injection
      cp.fork(args.workerModule, []);
    },

    // ---- safe variants ----

    safePing: (parent, args, ctx) => {
      // ok: vygl.javascript.graphql.resolver-command-injection
      return execFile("ping", ["-c", "1", args.host]);
    },

    safeStatic: (parent, args, ctx) => {
      // ok: vygl.javascript.graphql.resolver-command-injection
      return cp.exec("uptime");
    },

    // parent/root object is already-resolved server data, not attacker input:
    // reading a field off it must not be treated as a taint source
    reportName: (parent, args, ctx) => {
      // ok: vygl.javascript.graphql.resolver-command-injection
      return cp.exec("echo " + parent.displayName);
    },
  },
};

module.exports = { resolvers };

// --- precision audit ---
// An argv array that is merely NAMED `args` is not GraphQL resolver input.
function execFileSyncIgnore(cmd, args) {
  // ok: vygl.javascript.graphql.resolver-command-injection
  return execSync(cmd, args, { stdio: "ignore" });
}
function fromLocal(row) {
  const input = row.cells;
  // ok: vygl.javascript.graphql.resolver-command-injection
  return cp.exec("echo " + input.value);
}
// (cmd, args, options) has three parameters but is not (parent, args, context)
function runTool(cmd, args, options) {
  // ok: vygl.javascript.graphql.resolver-command-injection
  return spawn(cmd, args, { shell: true, cwd: options.cwd });
}

// --- review pass 2: field resolver whose parent is named after its type ---
const reviewResolvers2 = {
  Repo: {
    log: (repo, { ref }, ctx) => {
      // ruleid: vygl.javascript.graphql.resolver-command-injection
      return execSync("git log " + ref);
    },
    blame: (repo, args) => {
      // ruleid: vygl.javascript.graphql.resolver-command-injection
      return execSync("git blame " + args.file);
    },
  },
};
// a lower-case handler table is not a resolver map
const reviewToolHandlers = {
  run: (cmd, args) => {
    // ok: vygl.javascript.graphql.resolver-command-injection
    return execSync(cmd + " " + args.join(" "));
  },
};

// --- review pass 3: graphql-js rootValue object - root-level resolvers take the client
// arguments as their FIRST parameter ---
const reviewRoot = {
  viaRootArgs: (args) => {
    // ruleid: vygl.javascript.graphql.resolver-command-injection
    return exec("ls " + args.target);
  },
  viaRootDestructured({ target }, context) {
    // ruleid: vygl.javascript.graphql.resolver-command-injection
    return exec("ls " + target);
  },
};
app.use("/graphql", graphqlHTTP({ schema, rootValue: reviewRoot }));

// an object of one-parameter functions that is never used as a rootValue is not a resolver set
const reviewCommands = {
  run: (args) => {
    // ok: vygl.javascript.graphql.resolver-command-injection
    return exec("ls " + args.target);
  },
};
