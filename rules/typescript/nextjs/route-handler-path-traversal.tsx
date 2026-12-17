import { NextRequest, NextResponse } from 'next/server';
import fs from 'fs';
import path from 'path';

const BASE = '/var/app/uploads';

// --- App Router: searchParams ---
export async function GET(request: NextRequest) {
  const name = request.nextUrl.searchParams.get('file') ?? '';
  // ruleid: vygl.typescript.nextjs.route-handler-path-traversal
  const data = fs.readFileSync(name);
  return new NextResponse(data);
}

// --- App Router: request.json() body ---
export async function POST(request: NextRequest) {
  const body = await request.json();
  // ruleid: vygl.typescript.nextjs.route-handler-path-traversal
  const full = path.join(BASE, body.path);
  return NextResponse.json({ full });
}

// --- Pages Router legacy: req.query ---
export async function legacyHandler(req: any, res: any) {
  const doc = req.query.doc;
  // ruleid: vygl.typescript.nextjs.route-handler-path-traversal
  fs.createReadStream(doc).pipe(res);
}

// --- writeFile via body ---
export async function PUT(request: NextRequest) {
  const body = await request.json();
  const dest = body.filename;
  // ruleid: vygl.typescript.nextjs.route-handler-path-traversal
  fs.writeFileSync(path.join(BASE, dest), body.content);
  return NextResponse.json({ ok: true });
}

// --- appendFile via query ---
export async function PATCH(request: NextRequest) {
  const file = request.nextUrl.searchParams.get('file') ?? '';
  // ruleid: vygl.typescript.nextjs.route-handler-path-traversal
  fs.appendFileSync(path.join(BASE, file), 'extra');
  return NextResponse.json({ ok: true });
}

// --- unlink via body ---
export async function DELETE(request: NextRequest) {
  const body = await request.json();
  // ruleid: vygl.typescript.nextjs.route-handler-path-traversal
  fs.unlinkSync(path.join(BASE, body.name));
  return NextResponse.json({ ok: true });
}

// --- fs.promises.stat via query ---
export async function statHandler(request: NextRequest) {
  const p = request.nextUrl.searchParams.get('path') ?? '';
  // ruleid: vygl.typescript.nextjs.route-handler-path-traversal
  const info = await fs.promises.stat(path.join(BASE, p));
  return NextResponse.json(info);
}

// --- mkdir via body ---
export async function mkdirHandler(request: NextRequest) {
  const body = await request.json();
  // ruleid: vygl.typescript.nextjs.route-handler-path-traversal
  await fs.promises.mkdir(path.join(BASE, body.dir));
  return NextResponse.json({ ok: true });
}

// --- rm via body ---
export async function rmHandler(request: NextRequest) {
  const body = await request.json();
  // ruleid: vygl.typescript.nextjs.route-handler-path-traversal
  await fs.promises.rm(path.join(BASE, body.name));
  return NextResponse.json({ ok: true });
}

// --- path.resolve with body ---
export async function resolveHandler(request: NextRequest) {
  const body = await request.json();
  // ruleid: vygl.typescript.nextjs.route-handler-path-traversal
  const resolved = path.resolve(BASE, body.file);
  return NextResponse.json({ resolved });
}

// --- legacy req.body ---
export function legacyPost(req: any, res: any) {
  const file = req.body.filename;
  // ruleid: vygl.typescript.nextjs.route-handler-path-traversal
  fs.readFileSync(path.join(BASE, file));
  res.json({ ok: true });
}

// --- safe: path.basename sanitizer ---
export async function safe(request: NextRequest) {
  const name = request.nextUrl.searchParams.get('file') ?? '';
  const safeName = path.basename(name);
  const safePath = path.join(BASE, safeName);
  // ok: vygl.typescript.nextjs.route-handler-path-traversal
  const data = fs.readFileSync(safePath);
  return new NextResponse(data);
}

// --- safe: constant path ---
export async function safeConst(request: NextRequest) {
  // ok: vygl.typescript.nextjs.route-handler-path-traversal
  const data = fs.readFileSync('/var/app/static/index.html');
  return new NextResponse(data);
}

// Array/iterator callback: an element that merely has `.body`/`.query`/`.params`
// field is not an HTTP request (the handler anchor is name-bound, not arity-bound).
export function iteratorCallbackLookalike(comments: any[]) {
  return comments.map((comment, index) => {
    const file = comment.body.filename;
    // ok: vygl.typescript.nextjs.route-handler-path-traversal
    fs.readFileSync(path.join(BASE, file));
  });
}

// A callback registered inline on a router verb is a request handler whatever its
// parameters are called.
declare const lookalikeRouter: any;
lookalikeRouter.post('/lookalike', (comment, index) => {
    const file = comment.body.filename;
    // ruleid: vygl.typescript.nextjs.route-handler-path-traversal
    fs.readFileSync(path.join(BASE, file));
});

// --- containment guard: resolve, prefix-check against the base, exit early ---
export async function guardedDownload(request: NextRequest) {
  const name = request.nextUrl.searchParams.get('name') ?? '';
  // ok: vygl.typescript.nextjs.route-handler-path-traversal
  const target = path.resolve(BASE, name);
  if (!target.startsWith(BASE + path.sep)) {
    return NextResponse.json({ error: 'forbidden' }, { status: 403 });
  }
  // ok: vygl.typescript.nextjs.route-handler-path-traversal
  const data = fs.readFileSync(target);
  return new NextResponse(data);
}

// A prefix check that does not stop the request is not a guard.
export async function loggedOnlyDownload(request: NextRequest) {
  const name = request.nextUrl.searchParams.get('name') ?? '';
  // ruleid: vygl.typescript.nextjs.route-handler-path-traversal
  const target = path.resolve(BASE, name);
  if (!target.startsWith(BASE)) {
    console.warn('suspicious path', target);
  }
  // ruleid: vygl.typescript.nextjs.route-handler-path-traversal
  const data = fs.readFileSync(target);
  return new NextResponse(data);
}

// `.open(...)` on a non-fs receiver is not a filesystem sink.
export async function notFs(request: NextRequest) {
  const name = request.nextUrl.searchParams.get('name') ?? '';
  const tabs: any = {};
  // ok: vygl.typescript.nextjs.route-handler-path-traversal
  tabs.stat(name);
  return NextResponse.json({ ok: true });
}

// TypeScript: a first parameter typed as an HTTP request is a request whatever it
// is called; a parameter of an unrelated type is not.
export async function typedRequestLookalike(comment: Request, index: Response) {
    const file = comment.body.filename;
    // ruleid: vygl.typescript.nextjs.route-handler-path-traversal
    fs.readFileSync(path.join(BASE, file));
}

export async function typedOtherLookalike(comment: ReviewComment, index: number) {
    const file = comment.body.filename;
    // ok: vygl.typescript.nextjs.route-handler-path-traversal
    fs.readFileSync(path.join(BASE, file));
}

// A positive prefix test (hidden-file filter) is not a containment check: only a
// negated `startsWith` that exits early proves the path stayed under its base.
export async function dotfileFilter(request: NextRequest) {
  const name = request.nextUrl.searchParams.get('name') ?? '';
  if (name.startsWith('.')) {
    return NextResponse.json({ error: 'hidden' }, { status: 400 });
  }
  // ruleid: vygl.typescript.nextjs.route-handler-path-traversal
  const data = fs.readFileSync(name);
  return new NextResponse(data);
}

// A prefix test on the raw value is not containment: `uploads/../../etc/passwd`.
export async function rawPrefixDownload(request: NextRequest) {
  const name = request.nextUrl.searchParams.get('name') ?? '';
  if (!name.startsWith('uploads/')) {
    return NextResponse.json({ error: 'bad name' }, { status: 400 });
  }
  // ruleid: vygl.typescript.nextjs.route-handler-path-traversal
  const data = fs.readFileSync(name);
  return new NextResponse(data);
}

// Check-then-normalise: the prefix test ran on the raw value, the canonicalisation
// came afterwards, so `uploads/../../etc/passwd` passes the test and is then resolved.
export async function checkThenNormaliseDownload(request: NextRequest) {
  let name = request.nextUrl.searchParams.get('name') ?? '';
  if (!name.startsWith('uploads/')) {
    return NextResponse.json({ error: 'bad name' }, { status: 400 });
  }
  name = path.resolve(name);
  // ruleid: vygl.typescript.nextjs.route-handler-path-traversal
  const data = fs.readFileSync(name);
  return new NextResponse(data);
}

// Safe twin: canonicalise first, then test the canonical path.
export async function normaliseThenCheckDownload(request: NextRequest) {
  let name = request.nextUrl.searchParams.get('name') ?? '';
  name = path.resolve(name);
  if (!name.startsWith(process.cwd() + path.sep)) {
    return NextResponse.json({ error: 'bad name' }, { status: 400 });
  }
  // ok: vygl.typescript.nextjs.route-handler-path-traversal
  const data = fs.readFileSync(name);
  return new NextResponse(data);
}

// Rejecting `..` contains the value once it is joined under the base ...
export async function dotdotJoined(request: NextRequest) {
  const name = request.nextUrl.searchParams.get('name') ?? '';
  if (name.includes('..')) {
    return NextResponse.json({ error: 'bad name' }, { status: 400 });
  }
  // ok: vygl.typescript.nextjs.route-handler-path-traversal
  const data = fs.readFileSync(path.join(BASE, name));
  return new NextResponse(data);
}

// ... but not when it is handed straight to fs (absolute path).
export async function dotdotAbsolute(request: NextRequest) {
  const name = request.nextUrl.searchParams.get('name') ?? '';
  if (name.includes('..')) {
    return NextResponse.json({ error: 'bad name' }, { status: 400 });
  }
  // ruleid: vygl.typescript.nextjs.route-handler-path-traversal
  const data = fs.readFileSync(name);
  return new NextResponse(data);
}

// A handler is also recognised by a conventional response parameter name, an Express
// `next` parameter, a handler-typed binding, or a wrapper passed to a router verb.
export async function resNamedLookalike(comment, res) {
    const file = comment.body.filename;
    // ruleid: vygl.typescript.nextjs.route-handler-path-traversal
    fs.readFileSync(path.join(BASE, file));
}

export const nextNamedLookalike = async (comment, index, next) => {
    const file = comment.body.filename;
    // ruleid: vygl.typescript.nextjs.route-handler-path-traversal
    fs.readFileSync(path.join(BASE, file));
};

export const handlerTypedLookalike: RequestHandler = async (comment, index) => {
    const file = comment.body.filename;
    // ruleid: vygl.typescript.nextjs.route-handler-path-traversal
    fs.readFileSync(path.join(BASE, file));
};

lookalikeRouter.get('/wrapped', asyncWrap(async (comment, index) => {
    const file = comment.body.filename;
    // ruleid: vygl.typescript.nextjs.route-handler-path-traversal
    fs.readFileSync(path.join(BASE, file));
}));

// ... but a two-parameter function of an unrelated type, or an (err, res) client
// callback, is not a request handler.
export const comparatorTypedLookalike: Comparator = (comment, index) => {
    const file = comment.body.filename;
    // ok: vygl.typescript.nextjs.route-handler-path-traversal
    fs.readFileSync(path.join(BASE, file));
};

// A `..` test on the *joined* path is not a guard: path.join/resolve have already
// collapsed the `..` segments, so the check can never fire.
export async function dotdotAfterJoin(request: NextRequest) {
  const name = request.nextUrl.searchParams.get('name') ?? '';
  // ruleid: vygl.typescript.nextjs.route-handler-path-traversal
  const joined = path.join(BASE, name);
  if (joined.includes('..')) {
    return NextResponse.json({ error: 'forbidden' }, { status: 403 });
  }
  return streamFile(joined);
}

// A filesystem-only method name is a sink on any receiver (injected / wrapped fs).
declare const storage: any;
export async function wrappedFs(request: NextRequest) {
  const name = request.nextUrl.searchParams.get('name') ?? '';
  // ruleid: vygl.typescript.nextjs.route-handler-path-traversal
  const data = storage.readFileSync(name);
  return new NextResponse(data);
}

// A project request type (`RequestWithUser`, `TypedRequestBody<T>`) is an HTTP request as
// well, and so is the first parameter of a Koa-style `(c, next)` middleware ...
export async function projectRequestTypeLookalike(comment: RequestWithUser, index: number) {
    const file = comment.body.filename;
    // ruleid: vygl.typescript.nextjs.route-handler-path-traversal
    fs.readFileSync(path.join(BASE, file));
}

export const nextSecondLookalike = async (comment, next) => {
    const file = comment.body.filename;
    // ruleid: vygl.typescript.nextjs.route-handler-path-traversal
    fs.readFileSync(path.join(BASE, file));
};

// ... but an outgoing `RequestOptions` object or an `(err, next)` continuation is not.
export async function requestOptionsLookalike(comment: RequestOptions, index: number) {
    const file = comment.body.filename;
    // ok: vygl.typescript.nextjs.route-handler-path-traversal
    fs.readFileSync(path.join(BASE, file));
}

export const errNextLookalike = async (err, next) => {
    const file = err.body.filename;
    // ok: vygl.typescript.nextjs.route-handler-path-traversal
    fs.readFileSync(path.join(BASE, file));
};
