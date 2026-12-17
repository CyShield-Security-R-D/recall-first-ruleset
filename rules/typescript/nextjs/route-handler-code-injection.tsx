import { NextRequest, NextResponse } from 'next/server';
import vm from 'vm';

export async function GET(request: NextRequest) {
  const expr = request.nextUrl.searchParams.get('expr') ?? '';
  // ruleid: vygl.typescript.nextjs.route-handler-code-injection
  const result = eval(expr);
  return NextResponse.json({ result });
}

export async function POST(request: NextRequest) {
  const body = await request.json();
  // ruleid: vygl.typescript.nextjs.route-handler-code-injection
  const fn = new Function('ctx', body.code);
  return NextResponse.json({ out: fn({}) });
}

export async function PUT(request: NextRequest) {
  const body = await request.json();
  // ruleid: vygl.typescript.nextjs.route-handler-code-injection
  const out = vm.runInNewContext(body.script, {});
  return NextResponse.json({ out });
}

export async function safe(request: NextRequest) {
  const op = request.nextUrl.searchParams.get('op') ?? '';
  const ops: Record<string, () => number> = { inc: () => 1, dec: () => -1 };
  // ok: vygl.typescript.nextjs.route-handler-code-injection
  const result = (ops[op] ?? (() => 0))();
  return NextResponse.json({ result });
}

// Mitigated: the request value is only evaluated after it has been checked
// against an explicit server-side allowlist of permitted expressions.
const ALLOWED_EXPRS = ['1 + 1', '2 * 2'];

export async function PATCH(request: NextRequest) {
  const expr = request.nextUrl.searchParams.get('expr') ?? '';
  if (ALLOWED_EXPRS.includes(expr)) {
    // ok: vygl.typescript.nextjs.route-handler-code-injection
    const result = eval(expr);
    return NextResponse.json({ result });
  }
  return NextResponse.json({ error: 'expression not allowed' }, { status: 400 });
}

export async function DELETE(request: NextRequest) {
  const body = await request.json();
  if (!ALLOWED_EXPRS.includes(body.code)) {
    return NextResponse.json({ error: 'expression not allowed' }, { status: 400 });
  }
  // ok: vygl.typescript.nextjs.route-handler-code-injection
  const fn = new Function('ctx', body.code);
  return NextResponse.json({ out: fn({}) });
}

// Array/iterator callback: an element that merely has `.body`/`.query`/`.params`
// field is not an HTTP request (the handler anchor is name-bound, not arity-bound).
export function iteratorCallbackLookalike(snippets: any[]) {
  return snippets.map((snippet, index) => {
    // ok: vygl.typescript.nextjs.route-handler-code-injection
    return eval(snippet.body.code);
  });
}

// A callback registered inline on a router verb is a request handler whatever its
// parameters are called.
declare const lookalikeRouter: any;
lookalikeRouter.post('/lookalike', (snippet, index) => {
    // ruleid: vygl.typescript.nextjs.route-handler-code-injection
    return eval(snippet.body.code);
});

// TypeScript: a first parameter typed as an HTTP request is a request whatever it
// is called; a parameter of an unrelated type is not.
export async function typedRequestLookalike(snippet: Request, index: Response) {
    // ruleid: vygl.typescript.nextjs.route-handler-code-injection
    return eval(snippet.body.code);
}

export async function typedOtherLookalike(snippet: ReviewComment, index: number) {
    // ok: vygl.typescript.nextjs.route-handler-code-injection
    return eval(snippet.body.code);
}

// A handler is also recognised by a conventional response parameter name, an Express
// `next` parameter, a handler-typed binding, or a wrapper passed to a router verb.
export async function resNamedLookalike(snippet, res) {
    // ruleid: vygl.typescript.nextjs.route-handler-code-injection
    return eval(snippet.body.code);
}

export const nextNamedLookalike = async (snippet, index, next) => {
    // ruleid: vygl.typescript.nextjs.route-handler-code-injection
    return eval(snippet.body.code);
};

export const handlerTypedLookalike: RequestHandler = async (snippet, index) => {
    // ruleid: vygl.typescript.nextjs.route-handler-code-injection
    return eval(snippet.body.code);
};

lookalikeRouter.get('/wrapped', asyncWrap(async (snippet, index) => {
    // ruleid: vygl.typescript.nextjs.route-handler-code-injection
    return eval(snippet.body.code);
}));

// ... but a two-parameter function of an unrelated type, or an (err, res) client
// callback, is not a request handler.
export const comparatorTypedLookalike: Comparator = (snippet, index) => {
    // ok: vygl.typescript.nextjs.route-handler-code-injection
    return eval(snippet.body.code);
};

// A project request type (`RequestWithUser`, `TypedRequestBody<T>`) is an HTTP request as
// well, and so is the first parameter of a Koa-style `(c, next)` middleware ...
export async function projectRequestTypeLookalike(snippet: RequestWithUser, index: number) {
    // ruleid: vygl.typescript.nextjs.route-handler-code-injection
    return eval(snippet.body.code);
}

export const nextSecondLookalike = async (snippet, next) => {
    // ruleid: vygl.typescript.nextjs.route-handler-code-injection
    return eval(snippet.body.code);
};

// ... but an outgoing `RequestOptions` object or an `(err, next)` continuation is not.
export async function requestOptionsLookalike(snippet: RequestOptions, index: number) {
    // ok: vygl.typescript.nextjs.route-handler-code-injection
    return eval(snippet.body.code);
}

export const errNextLookalike = async (err, next) => {
    // ok: vygl.typescript.nextjs.route-handler-code-injection
    return eval(err.body.code);
};
