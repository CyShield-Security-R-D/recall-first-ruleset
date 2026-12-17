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
