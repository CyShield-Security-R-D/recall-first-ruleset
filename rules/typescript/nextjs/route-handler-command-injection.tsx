import { NextRequest, NextResponse } from 'next/server';
import { exec, execFile, execSync, execFileSync, spawn, spawnSync, fork } from 'child_process';
import * as cp from 'child_process';

// --- App Router: GET with searchParams ---
export async function GET(request: NextRequest) {
  const host = request.nextUrl.searchParams.get('host') ?? '';
  // ruleid: vygl.typescript.nextjs.route-handler-command-injection
  exec(`ping -c 1 ${host}`, (err, out) => {});
  return NextResponse.json({ ok: true });
}

// --- App Router: POST with json body ---
export async function POST(request: NextRequest) {
  const body = await request.json();
  // ruleid: vygl.typescript.nextjs.route-handler-command-injection
  const out = execSync('convert ' + body.file + ' out.png');
  return NextResponse.json({ out: out.toString() });
}

// --- App Router: formData source ---
export async function PUT(request: NextRequest) {
  const form = await request.formData();
  const script = form.get('script') as string;
  // ruleid: vygl.typescript.nextjs.route-handler-command-injection
  execFile(script, []);
  return NextResponse.json({ ok: true });
}

// --- App Router: text() source ---
export async function PATCH(request: NextRequest) {
  const cmd = await request.text();
  // ruleid: vygl.typescript.nextjs.route-handler-command-injection
  execSync(cmd);
  return NextResponse.json({ ok: true });
}

// --- App Router: headers source ---
export async function DELETE(request: NextRequest) {
  const tool = request.headers.get('x-tool') ?? '';
  // ruleid: vygl.typescript.nextjs.route-handler-command-injection
  spawn(tool, []);
  return NextResponse.json({ ok: true });
}

// --- Pages Router: req.query ---
export async function legacyHandler(req: any, res: any) {
  const tag = req.query.tag;
  // ruleid: vygl.typescript.nextjs.route-handler-command-injection
  exec('git checkout ' + tag);
  res.json({ ok: true });
}

// --- Pages Router: req.body ---
export async function legacyPost(req: any, res: any) {
  const file = req.body.file;
  // ruleid: vygl.typescript.nextjs.route-handler-command-injection
  execFileSync(file, []);
  res.json({ ok: true });
}

// --- spawnSync variant ---
export async function spawnSyncHandler(request: NextRequest) {
  const tool = request.nextUrl.searchParams.get('tool') ?? '';
  // ruleid: vygl.typescript.nextjs.route-handler-command-injection
  spawnSync(tool, []);
  return NextResponse.json({ ok: true });
}

// --- fork variant ---
export async function forkHandler(request: NextRequest) {
  const mod = (await request.json()).module;
  // ruleid: vygl.typescript.nextjs.route-handler-command-injection
  fork(mod);
  return NextResponse.json({ ok: true });
}

// --- cp namespace ---
export async function nsHandler(request: NextRequest) {
  const host = request.nextUrl.searchParams.get('host') ?? '';
  // ruleid: vygl.typescript.nextjs.route-handler-command-injection
  cp.execSync('nslookup ' + host);
  return NextResponse.json({ ok: true });
}

// --- safe: execFile with allowlisted static binary + arg array ---
export async function safe(request: NextRequest) {
  const host = request.nextUrl.searchParams.get('host') ?? '';
  if (!/^[a-z0-9.-]+$/.test(host)) throw new Error('bad host');
  // ok: vygl.typescript.nextjs.route-handler-command-injection
  execFile('ping', ['-c', '1', host]);
  return NextResponse.json({ ok: true });
}

// --- safe: constant command ---
export async function safeDiag() {
  // ok: vygl.typescript.nextjs.route-handler-command-injection
  execSync('uptime');
  return NextResponse.json({ ok: true });
}

// Array/iterator callback: an element that merely has `.body`/`.query`/`.params`
// field is not an HTTP request (the handler anchor is name-bound, not arity-bound).
export function iteratorCallbackLookalike(comments: any[]) {
  return comments.map((comment, index) => {
    const tag = comment.query.tag;
    // ok: vygl.typescript.nextjs.route-handler-command-injection
    exec('git checkout ' + tag);
  });
}

// A callback registered inline on a router verb is a request handler whatever its
// parameters are called.
declare const lookalikeRouter: any;
lookalikeRouter.post('/lookalike', (comment, index) => {
    const tag = comment.query.tag;
    // ruleid: vygl.typescript.nextjs.route-handler-command-injection
    exec('git checkout ' + tag);
});

// RegExp.prototype.exec on request data is a regex match, not a process launch.
export async function parseRange(request: NextRequest) {
  const range = request.headers.get('range') ?? '';
  const RANGE_RE = /^bytes=(\d+)-(\d*)$/;
  // ok: vygl.typescript.nextjs.route-handler-command-injection
  const m = RANGE_RE.exec(range);
  return NextResponse.json({ start: m?.[1] });
}

export async function viaNamespace(request: NextRequest) {
  const host = request.nextUrl.searchParams.get('host') ?? '';
  // ruleid: vygl.typescript.nextjs.route-handler-command-injection
  cp.exec('ping -c1 ' + host);
  return NextResponse.json({ ok: true });
}

// TypeScript: a first parameter typed as an HTTP request is a request whatever it
// is called; a parameter of an unrelated type is not.
export async function typedRequestLookalike(comment: Request, index: Response) {
    const tag = comment.query.tag;
    // ruleid: vygl.typescript.nextjs.route-handler-command-injection
    exec('git checkout ' + tag);
}

export async function typedOtherLookalike(comment: ReviewComment, index: number) {
    const tag = comment.query.tag;
    // ok: vygl.typescript.nextjs.route-handler-command-injection
    exec('git checkout ' + tag);
}

declare const workerPool: any;
declare const SLUG_RE: RegExp;

// Receiver binding for the names child_process shares with other APIs.
export async function PATCH(request: NextRequest) {
  const body = await request.json();
  // a child_process handle injected under its conventional name
  // ruleid: vygl.typescript.nextjs.route-handler-command-injection
  this.childProcess.spawn(body.tool);
  // execSync / execFile exist only on child_process: no receiver binding needed
  // ruleid: vygl.typescript.nextjs.route-handler-command-injection
  runner.execSync(body.tool);
  // RegExp.prototype.exec and a worker pool are not shells
  // ok: vygl.typescript.nextjs.route-handler-command-injection
  SLUG_RE.exec(body.slug);
  // ok: vygl.typescript.nextjs.route-handler-command-injection
  workerPool.spawn(body.job);
  return NextResponse.json({ ok: true });
}

// A handler is also recognised by a conventional response parameter name, an Express
// `next` parameter, a handler-typed binding, or a wrapper passed to a router verb.
export async function resNamedLookalike(comment, res) {
    const tag = comment.query.tag;
    // ruleid: vygl.typescript.nextjs.route-handler-command-injection
    exec('git checkout ' + tag);
}

export const nextNamedLookalike = async (comment, index, next) => {
    const tag = comment.query.tag;
    // ruleid: vygl.typescript.nextjs.route-handler-command-injection
    exec('git checkout ' + tag);
};

export const handlerTypedLookalike: RequestHandler = async (comment, index) => {
    const tag = comment.query.tag;
    // ruleid: vygl.typescript.nextjs.route-handler-command-injection
    exec('git checkout ' + tag);
};

lookalikeRouter.get('/wrapped', asyncWrap(async (comment, index) => {
    const tag = comment.query.tag;
    // ruleid: vygl.typescript.nextjs.route-handler-command-injection
    exec('git checkout ' + tag);
}));

// ... but a two-parameter function of an unrelated type, or an (err, res) client
// callback, is not a request handler.
export const comparatorTypedLookalike: Comparator = (comment, index) => {
    const tag = comment.query.tag;
    // ok: vygl.typescript.nextjs.route-handler-command-injection
    exec('git checkout ' + tag);
};

// child_process reached through an inline require or a dynamic import.
export async function PATCH(request: NextRequest) {
  const tool = request.nextUrl.searchParams.get('tool');
  // ruleid: vygl.typescript.nextjs.route-handler-command-injection
  require('child_process').exec(tool);
  const lazy = await import('node:child_process');
  // ruleid: vygl.typescript.nextjs.route-handler-command-injection
  lazy.exec(tool);
  const matcher = /^[a-z]+$/;
  // ok: vygl.typescript.nextjs.route-handler-command-injection
  matcher.exec(tool);
  return NextResponse.json({ ok: true });
}

// A process module handle under a conventional name that was not imported here.
declare const subprocess: any;
declare const workerPool: any;
export async function OPTIONS(request: NextRequest) {
  const tool = request.nextUrl.searchParams.get('tool');
  // ruleid: vygl.typescript.nextjs.route-handler-command-injection
  subprocess.spawn(tool, { shell: true });
  // ok: vygl.typescript.nextjs.route-handler-command-injection
  workerPool.spawn(tool);
  return NextResponse.json({ ok: true });
}

// A project request type (`RequestWithUser`, `TypedRequestBody<T>`) is an HTTP request as
// well, and so is the first parameter of a Koa-style `(c, next)` middleware ...
export async function projectRequestTypeLookalike(comment: RequestWithUser, index: number) {
    const tag = comment.query.tag;
    // ruleid: vygl.typescript.nextjs.route-handler-command-injection
    exec('git checkout ' + tag);
}

export const nextSecondLookalike = async (comment, next) => {
    const tag = comment.query.tag;
    // ruleid: vygl.typescript.nextjs.route-handler-command-injection
    exec('git checkout ' + tag);
};

// ... but an outgoing `RequestOptions` object or an `(err, next)` continuation is not.
export async function requestOptionsLookalike(comment: RequestOptions, index: number) {
    const tag = comment.query.tag;
    // ok: vygl.typescript.nextjs.route-handler-command-injection
    exec('git checkout ' + tag);
}

export const errNextLookalike = async (err, next) => {
    const tag = err.query.tag;
    // ok: vygl.typescript.nextjs.route-handler-command-injection
    exec('git checkout ' + tag);
};

// Process-module handles under other conventional names (`nodeCp`, `processRunner`,
// Bun's `Bun.spawn`); a scheduler's `.fork(...)` is not a process launch.
declare const nodeCp: any;
declare const processRunner: any;
declare const Bun: any;
declare const scheduler: any;
export async function namedProcessHandles(request: NextRequest) {
  const tool = request.nextUrl.searchParams.get('tool');
  // ruleid: vygl.typescript.nextjs.route-handler-command-injection
  nodeCp.exec('git log ' + tool);
  // ruleid: vygl.typescript.nextjs.route-handler-command-injection
  processRunner.spawn(tool, { shell: true });
  // ruleid: vygl.typescript.nextjs.route-handler-command-injection
  Bun.spawn(tool);
  // ok: vygl.typescript.nextjs.route-handler-command-injection
  scheduler.fork(tool);
  return NextResponse.json({ ok: true });
}
