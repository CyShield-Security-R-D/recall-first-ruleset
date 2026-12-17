import { NextRequest, NextResponse } from 'next/server';
import shell from 'shelljs';
import { execa, execaCommand } from 'execa';
import crossSpawn from 'cross-spawn';
import cmd from 'node-cmd';
import open from 'open';
import sudo from 'sudo-prompt';

// --- shelljs.exec with searchParams source ---
export async function GET(request: NextRequest) {
  const host = request.nextUrl.searchParams.get('host') ?? '';
  // ruleid: vygl.typescript.nextjs.route-handler-shell-library-injection
  shell.exec('ping -c1 ' + host);
  return NextResponse.json({ ok: true });
}

// --- shelljs.exec with json body ---
export async function POST(request: NextRequest) {
  const body = await request.json();
  // ruleid: vygl.typescript.nextjs.route-handler-shell-library-injection
  shell.exec(body.cmd, { async: true });
  return NextResponse.json({ ok: true });
}

// --- execa with formData ---
export async function PUT(request: NextRequest) {
  const form = await request.formData();
  const file = form.get('file') as string;
  // ruleid: vygl.typescript.nextjs.route-handler-shell-library-injection
  await execa(file, []);
  return NextResponse.json({ ok: true });
}

// --- execaCommand with text body ---
export async function PATCH(request: NextRequest) {
  const userCmd = await request.text();
  // ruleid: vygl.typescript.nextjs.route-handler-shell-library-injection
  await execaCommand(userCmd);
  return NextResponse.json({ ok: true });
}

// --- cross-spawn with header source ---
export async function DELETE(request: NextRequest) {
  const tool = request.headers.get('x-tool') ?? '';
  // ruleid: vygl.typescript.nextjs.route-handler-shell-library-injection
  crossSpawn(tool, []);
  return NextResponse.json({ ok: true });
}

// --- node-cmd.run ---
export async function cmdRun(request: NextRequest) {
  const script = request.nextUrl.searchParams.get('script') ?? '';
  // ruleid: vygl.typescript.nextjs.route-handler-shell-library-injection
  cmd.run(script);
  return NextResponse.json({ ok: true });
}

// --- node-cmd.get ---
export async function cmdGet(request: NextRequest) {
  const script = request.nextUrl.searchParams.get('script') ?? '';
  // ruleid: vygl.typescript.nextjs.route-handler-shell-library-injection
  cmd.get(script, (err: any, data: any) => {});
  return NextResponse.json({ ok: true });
}

// --- open/opn ---
export async function openUrl(request: NextRequest) {
  const url = (await request.json()).url;
  // ruleid: vygl.typescript.nextjs.route-handler-shell-library-injection
  await open(url);
  return NextResponse.json({ ok: true });
}

// --- sudo-prompt.exec ---
export async function sudoRun(request: NextRequest) {
  const userCmd = (await request.json()).cmd;
  // ruleid: vygl.typescript.nextjs.route-handler-shell-library-injection
  sudo.exec(userCmd, { name: 'App' }, (err: any) => {});
  return NextResponse.json({ ok: true });
}

// --- ssh2 remote exec ---
export async function sshExec(request: NextRequest) {
  const userCmd = request.nextUrl.searchParams.get('cmd') ?? '';
  const conn: any = {};
  // ruleid: vygl.typescript.nextjs.route-handler-shell-library-injection
  conn.exec(userCmd, (err: any, stream: any) => {});
  return NextResponse.json({ ok: true });
}

// --- pages router: req.query ---
export async function legacyHandler(req: any, res: any) {
  const tag = req.query.tag;
  // ruleid: vygl.typescript.nextjs.route-handler-shell-library-injection
  shell.exec('git tag ' + tag);
  res.json({ ok: true });
}

// --- safe: constant shell.exec ---
export async function safeShell() {
  // ok: vygl.typescript.nextjs.route-handler-shell-library-injection
  shell.exec('uptime');
  return NextResponse.json({ ok: true });
}

// --- safe: constant execa ---
export async function safeExeca() {
  // ok: vygl.typescript.nextjs.route-handler-shell-library-injection
  await execa('git', ['status']);
  return NextResponse.json({ ok: true });
}

// Mitigation named by the message: validate input against a strict allowlist
// and never build the command string out of request data.
const ALLOWED_COMMANDS: Record<string, string> = {
  uptime: 'uptime',
  disk: 'df -h',
};
const ALLOWED_BINARIES = new Set(['git', 'ls']);

function assertAllowedBinary(raw: string): string {
  if (!ALLOWED_BINARIES.has(raw)) {
    throw new Error('binary not allowed');
  }
  return raw;
}

// safe — request data only selects a key; the command itself is a constant
export async function allowlistedTool(request: NextRequest) {
  const command = ALLOWED_COMMANDS[request.nextUrl.searchParams.get('tool') ?? ''];
  if (!command) return NextResponse.json({ error: 'unknown tool' }, { status: 400 });
  // ok: vygl.typescript.nextjs.route-handler-shell-library-injection
  shell.exec(command);
  return NextResponse.json({ ok: true });
}

// safe — value checked against a strict allowlist before it is executed
export async function validatedBinary(request: NextRequest) {
  const bin = assertAllowedBinary(await request.text());
  // ok: vygl.typescript.nextjs.route-handler-shell-library-injection
  await execa(bin, []);
  return NextResponse.json({ ok: true });
}

// Array/iterator callback: an element that merely has `.body`/`.query`/`.params`
// field is not an HTTP request (the handler anchor is name-bound, not arity-bound).
export function iteratorCallbackLookalike(comments: any[]) {
  return comments.map((comment, index) => {
    const tag = comment.query.tag;
    // ok: vygl.typescript.nextjs.route-handler-shell-library-injection
    shell.exec('git tag ' + tag);
  });
}

// A callback registered inline on a router verb is a request handler whatever its
// parameters are called.
declare const lookalikeRouter: any;
lookalikeRouter.post('/lookalike', (comment, index) => {
    const tag = comment.query.tag;
    // ruleid: vygl.typescript.nextjs.route-handler-shell-library-injection
    shell.exec('git tag ' + tag);
});

const VERSION_RE = /^v(\d+)\.(\d+)$/;

export async function parseVersion(request: NextRequest) {
  const v = request.nextUrl.searchParams.get('v') ?? '';
  // RegExp.prototype.exec on request data is a regex match, not a shell command.
  // ok: vygl.typescript.nextjs.route-handler-shell-library-injection
  const m = VERSION_RE.exec(v);
  return NextResponse.json({ major: m?.[1] });
}

// TypeScript: a first parameter typed as an HTTP request is a request whatever it
// is called; a parameter of an unrelated type is not.
export async function typedRequestLookalike(comment: Request, index: Response) {
    const tag = comment.query.tag;
    // ruleid: vygl.typescript.nextjs.route-handler-shell-library-injection
    shell.exec('git tag ' + tag);
}

export async function typedOtherLookalike(comment: ReviewComment, index: number) {
    const tag = comment.query.tag;
    // ok: vygl.typescript.nextjs.route-handler-shell-library-injection
    shell.exec('git tag ' + tag);
}

// A handler is also recognised by a conventional response parameter name, an Express
// `next` parameter, a handler-typed binding, or a wrapper passed to a router verb.
export async function resNamedLookalike(comment, res) {
    const tag = comment.query.tag;
    // ruleid: vygl.typescript.nextjs.route-handler-shell-library-injection
    shell.exec('git tag ' + tag);
}

export const nextNamedLookalike = async (comment, index, next) => {
    const tag = comment.query.tag;
    // ruleid: vygl.typescript.nextjs.route-handler-shell-library-injection
    shell.exec('git tag ' + tag);
};

export const handlerTypedLookalike: RequestHandler = async (comment, index) => {
    const tag = comment.query.tag;
    // ruleid: vygl.typescript.nextjs.route-handler-shell-library-injection
    shell.exec('git tag ' + tag);
};

lookalikeRouter.get('/wrapped', asyncWrap(async (comment, index) => {
    const tag = comment.query.tag;
    // ruleid: vygl.typescript.nextjs.route-handler-shell-library-injection
    shell.exec('git tag ' + tag);
}));

// ... but a two-parameter function of an unrelated type, or an (err, res) client
// callback, is not a request handler.
export const comparatorTypedLookalike: Comparator = (comment, index) => {
    const tag = comment.query.tag;
    // ok: vygl.typescript.nextjs.route-handler-shell-library-injection
    shell.exec('git tag ' + tag);
};

// A shell handle under a shell-like name that was not imported in this file.
declare const remoteShell: any;
export async function namedShell(request: NextRequest) {
  const tool = request.nextUrl.searchParams.get('tool');
  // ruleid: vygl.typescript.nextjs.route-handler-shell-library-injection
  remoteShell.exec(tool);
  return NextResponse.json({ ok: true });
}

// A project wrapper under a neutral name: the command line built in place is the
// evidence. A regex match and SQL text passed to `.exec` are not shell commands.
declare const utils: any;
declare const store: any;
declare const HOST_RE: RegExp;
export async function wrapperExec(request: NextRequest) {
  const host = request.nextUrl.searchParams.get('host');
  // ruleid: vygl.typescript.nextjs.route-handler-shell-library-injection
  utils.exec('ping -c 1 ' + host);
  // ruleid: vygl.typescript.nextjs.route-handler-shell-library-injection
  utils.exec(`nslookup ${host}`);
  // ok: vygl.typescript.nextjs.route-handler-shell-library-injection
  HOST_RE.exec(`${host}`);
  // ok: vygl.typescript.nextjs.route-handler-shell-library-injection
  store.exec("DELETE FROM hosts WHERE name = '" + host + "'");
  return NextResponse.json({ ok: true });
}

// A project request type (`RequestWithUser`, `TypedRequestBody<T>`) is an HTTP request as
// well, and so is the first parameter of a Koa-style `(c, next)` middleware ...
export async function projectRequestTypeLookalike(comment: RequestWithUser, index: number) {
    const tag = comment.query.tag;
    // ruleid: vygl.typescript.nextjs.route-handler-shell-library-injection
    shell.exec('git tag ' + tag);
}

export const nextSecondLookalike = async (comment, next) => {
    const tag = comment.query.tag;
    // ruleid: vygl.typescript.nextjs.route-handler-shell-library-injection
    shell.exec('git tag ' + tag);
};

// ... but an outgoing `RequestOptions` object or an `(err, next)` continuation is not.
export async function requestOptionsLookalike(comment: RequestOptions, index: number) {
    const tag = comment.query.tag;
    // ok: vygl.typescript.nextjs.route-handler-shell-library-injection
    shell.exec('git tag ' + tag);
}

export const errNextLookalike = async (err, next) => {
    const tag = err.query.tag;
    // ok: vygl.typescript.nextjs.route-handler-shell-library-injection
    shell.exec('git tag ' + tag);
};

// One-argument `.exec(cmd)` on a container / sandbox executor is a command whatever the
// string looks like; on a matcher it is a regex match.
declare const sandbox: any;
declare const dockerContainer: any;
declare const matcher: any;
export async function containerExec(request: NextRequest) {
  const cmd = request.nextUrl.searchParams.get('cmd');
  // ruleid: vygl.typescript.nextjs.route-handler-shell-library-injection
  sandbox.exec(cmd);
  // ruleid: vygl.typescript.nextjs.route-handler-shell-library-injection
  dockerContainer.exec(cmd);
  // ok: vygl.typescript.nextjs.route-handler-shell-library-injection
  matcher.exec(cmd);
  return NextResponse.json({ ok: true });
}
