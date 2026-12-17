import { NextRequest, NextResponse } from 'next/server';
import { exec, execSync, execFile } from 'child_process';
import { promisify } from 'util';
import * as util from 'util';
import * as cp from 'child_process';

// --- searchParams source + util.promisify(exec) ---
export async function GET(request: NextRequest) {
  const host = request.nextUrl.searchParams.get('host') ?? '';
  // ruleid: vygl.typescript.nextjs.route-handler-promisify-exec-injection
  await util.promisify(exec)('ping -c1 ' + host);
  return NextResponse.json({ ok: true });
}

// --- json body + promisify(exec) destructured ---
export async function POST(request: NextRequest) {
  const { cmd } = await request.json();
  // ruleid: vygl.typescript.nextjs.route-handler-promisify-exec-injection
  await promisify(exec)(cmd);
  return NextResponse.json({ ok: true });
}

// --- text body + util.promisify(execSync) ---
export async function PATCH(request: NextRequest) {
  const userCmd = await request.text();
  // ruleid: vygl.typescript.nextjs.route-handler-promisify-exec-injection
  await util.promisify(execSync)(userCmd);
  return NextResponse.json({ ok: true });
}

// --- req.query pages router + util.promisify(cp.exec) ---
export async function legacyHandler(req: any, res: any) {
  const tag = req.query.tag;
  // ruleid: vygl.typescript.nextjs.route-handler-promisify-exec-injection
  await util.promisify(cp.exec)('git checkout ' + tag);
  res.json({ ok: true });
}

// --- safe: promisify(execFile) with fixed binary ---
export async function safe(request: NextRequest) {
  const host = request.nextUrl.searchParams.get('host') ?? '';
  if (!/^[a-z0-9.-]+$/.test(host)) throw new Error('bad host');
  // ok: vygl.typescript.nextjs.route-handler-promisify-exec-injection
  await util.promisify(execFile)('ping', ['-c1', host]);
  return NextResponse.json({ ok: true });
}

// --- safe: constant command ---
export async function safeDiag() {
  // ok: vygl.typescript.nextjs.route-handler-promisify-exec-injection
  await util.promisify(exec)('uptime');
  return NextResponse.json({ ok: true });
}

// --- mitigated: allowlist lookup maps the request value onto a fixed command ---
const ALLOWED_COMMANDS: Record<string, string> = {
  uptime: 'uptime',
  disk: 'df -h',
};

export async function PUT(request: NextRequest) {
  const key = request.nextUrl.searchParams.get('cmd') ?? '';
  const cmd = ALLOWED_COMMANDS[key];
  if (!cmd) throw new Error('command not allowed');
  // ok: vygl.typescript.nextjs.route-handler-promisify-exec-injection
  await util.promisify(exec)(cmd);
  return NextResponse.json({ ok: true });
}

// Array/iterator callback: an element that merely has `.body`/`.query`/`.params`
// field is not an HTTP request (the handler anchor is name-bound, not arity-bound).
export function iteratorCallbackLookalike(comments: any[]) {
  return comments.map(async (comment, index) => {
    const tag = comment.query.tag;
    // ok: vygl.typescript.nextjs.route-handler-promisify-exec-injection
    await util.promisify(cp.exec)('git checkout ' + tag);
  });
}

// A callback registered inline on a router verb is a request handler whatever its
// parameters are called.
declare const lookalikeRouter: any;
lookalikeRouter.post('/lookalike', async (comment, index) => {
    const tag = comment.query.tag;
    // ruleid: vygl.typescript.nextjs.route-handler-promisify-exec-injection
    await util.promisify(cp.exec)('git checkout ' + tag);
});

// TypeScript: a first parameter typed as an HTTP request is a request whatever it
// is called; a parameter of an unrelated type is not.
export async function typedRequestLookalike(comment: Request, index: Response) {
    const tag = comment.query.tag;
    // ruleid: vygl.typescript.nextjs.route-handler-promisify-exec-injection
    await util.promisify(cp.exec)('git checkout ' + tag);
}

export async function typedOtherLookalike(comment: ReviewComment, index: number) {
    const tag = comment.query.tag;
    // ok: vygl.typescript.nextjs.route-handler-promisify-exec-injection
    await util.promisify(cp.exec)('git checkout ' + tag);
}

// A handler is also recognised by a conventional response parameter name, an Express
// `next` parameter, a handler-typed binding, or a wrapper passed to a router verb.
export async function resNamedLookalike(comment, res) {
    const tag = comment.query.tag;
    // ruleid: vygl.typescript.nextjs.route-handler-promisify-exec-injection
    await util.promisify(cp.exec)('git checkout ' + tag);
}

export const nextNamedLookalike = async (comment, index, next) => {
    const tag = comment.query.tag;
    // ruleid: vygl.typescript.nextjs.route-handler-promisify-exec-injection
    await util.promisify(cp.exec)('git checkout ' + tag);
};

export const handlerTypedLookalike: RequestHandler = async (comment, index) => {
    const tag = comment.query.tag;
    // ruleid: vygl.typescript.nextjs.route-handler-promisify-exec-injection
    await util.promisify(cp.exec)('git checkout ' + tag);
};

lookalikeRouter.get('/wrapped', asyncWrap(async (comment, index) => {
    const tag = comment.query.tag;
    // ruleid: vygl.typescript.nextjs.route-handler-promisify-exec-injection
    await util.promisify(cp.exec)('git checkout ' + tag);
}));

// ... but a two-parameter function of an unrelated type, or an (err, res) client
// callback, is not a request handler.
export const comparatorTypedLookalike: Comparator = (comment, index) => {
    const tag = comment.query.tag;
    // ok: vygl.typescript.nextjs.route-handler-promisify-exec-injection
    await util.promisify(cp.exec)('git checkout ' + tag);
};

// A project request type (`RequestWithUser`, `TypedRequestBody<T>`) is an HTTP request as
// well, and so is the first parameter of a Koa-style `(c, next)` middleware ...
export async function projectRequestTypeLookalike(comment: RequestWithUser, index: number) {
    const tag = comment.query.tag;
    // ruleid: vygl.typescript.nextjs.route-handler-promisify-exec-injection
    await util.promisify(cp.exec)('git checkout ' + tag);
}

export const nextSecondLookalike = async (comment, next) => {
    const tag = comment.query.tag;
    // ruleid: vygl.typescript.nextjs.route-handler-promisify-exec-injection
    await util.promisify(cp.exec)('git checkout ' + tag);
};

// ... but an outgoing `RequestOptions` object or an `(err, next)` continuation is not.
export async function requestOptionsLookalike(comment: RequestOptions, index: number) {
    const tag = comment.query.tag;
    // ok: vygl.typescript.nextjs.route-handler-promisify-exec-injection
    await util.promisify(cp.exec)('git checkout ' + tag);
}

export const errNextLookalike = async (err, next) => {
    const tag = err.query.tag;
    // ok: vygl.typescript.nextjs.route-handler-promisify-exec-injection
    await util.promisify(cp.exec)('git checkout ' + tag);
};
