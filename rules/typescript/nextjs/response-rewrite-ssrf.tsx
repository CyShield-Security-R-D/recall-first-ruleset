import { NextRequest, NextResponse } from 'next/server';

const UPSTREAMS: Record<string, string> = {
  blog: 'https://blog.internal.example.com',
};

export function middleware(request: NextRequest) {
  const upstream = request.nextUrl.searchParams.get('upstream') ?? '';
  // ruleid: vygl.typescript.nextjs.response-rewrite-ssrf
  return NextResponse.rewrite(upstream);
}

export function proxy(request: NextRequest) {
  const host = request.nextUrl.searchParams.get('host') ?? '';
  // ruleid: vygl.typescript.nextjs.response-rewrite-ssrf
  return NextResponse.rewrite(new URL(`https://${host}/api`));
}

export function safeMiddleware(request: NextRequest) {
  // ok: vygl.typescript.nextjs.response-rewrite-ssrf
  return NextResponse.rewrite(new URL('/index', UPSTREAMS.blog));
}

const ALLOWED_HOSTS = ['blog.internal.example.com', 'docs.internal.example.com'];

export function allowlistedLookup(request: NextRequest) {
  const key = request.nextUrl.searchParams.get('upstream') ?? '';
  // ok: vygl.typescript.nextjs.response-rewrite-ssrf
  return NextResponse.rewrite(new URL('/index', UPSTREAMS[key]));
}

export function allowlistedCheck(request: NextRequest) {
  const raw = request.nextUrl.searchParams.get('host') ?? '';
  const host = ALLOWED_HOSTS.includes(raw) ? raw : ALLOWED_HOSTS[0];
  // ok: vygl.typescript.nextjs.response-rewrite-ssrf
  return NextResponse.rewrite(new URL(`https://${host}/api`));
}

// Array/iterator callback: an element that merely has `.body`/`.query`/`.params`
// field is not an HTTP request (the handler anchor is name-bound, not arity-bound).
export function iteratorCallbackLookalike(links: any[]) {
  return links.map((link, index) => {
    // ok: vygl.typescript.nextjs.response-rewrite-ssrf
    return NextResponse.rewrite(link.query.target);
  });
}

// A callback registered inline on a router verb is a request handler whatever its
// parameters are called.
declare const lookalikeRouter: any;
lookalikeRouter.post('/lookalike', (link, index) => {
    // ruleid: vygl.typescript.nextjs.response-rewrite-ssrf
    return NextResponse.rewrite(link.query.target);
});

// TypeScript: a first parameter typed as an HTTP request is a request whatever it
// is called; a parameter of an unrelated type is not.
export async function typedRequestLookalike(link: Request, index: Response) {
    // ruleid: vygl.typescript.nextjs.response-rewrite-ssrf
    return NextResponse.rewrite(link.query.target);
}

export async function typedOtherLookalike(link: ReviewComment, index: number) {
    // ok: vygl.typescript.nextjs.response-rewrite-ssrf
    return NextResponse.rewrite(link.query.target);
}

// A handler is also recognised by a conventional response parameter name, an Express
// `next` parameter, a handler-typed binding, or a wrapper passed to a router verb.
export async function resNamedLookalike(link, res) {
    // ruleid: vygl.typescript.nextjs.response-rewrite-ssrf
    return NextResponse.rewrite(link.query.target);
}

export const nextNamedLookalike = async (link, index, next) => {
    // ruleid: vygl.typescript.nextjs.response-rewrite-ssrf
    return NextResponse.rewrite(link.query.target);
};

export const handlerTypedLookalike: RequestHandler = async (link, index) => {
    // ruleid: vygl.typescript.nextjs.response-rewrite-ssrf
    return NextResponse.rewrite(link.query.target);
};

lookalikeRouter.get('/wrapped', asyncWrap(async (link, index) => {
    // ruleid: vygl.typescript.nextjs.response-rewrite-ssrf
    return NextResponse.rewrite(link.query.target);
}));

// ... but a two-parameter function of an unrelated type, or an (err, res) client
// callback, is not a request handler.
export const comparatorTypedLookalike: Comparator = (link, index) => {
    // ok: vygl.typescript.nextjs.response-rewrite-ssrf
    return NextResponse.rewrite(link.query.target);
};

// A project request type (`RequestWithUser`, `TypedRequestBody<T>`) is an HTTP request as
// well, and so is the first parameter of a Koa-style `(c, next)` middleware ...
export async function projectRequestTypeLookalike(link: RequestWithUser, index: number) {
    // ruleid: vygl.typescript.nextjs.response-rewrite-ssrf
    return NextResponse.rewrite(link.query.target);
}

export const nextSecondLookalike = async (link, next) => {
    // ruleid: vygl.typescript.nextjs.response-rewrite-ssrf
    return NextResponse.rewrite(link.query.target);
};

// ... but an outgoing `RequestOptions` object or an `(err, next)` continuation is not.
export async function requestOptionsLookalike(link: RequestOptions, index: number) {
    // ok: vygl.typescript.nextjs.response-rewrite-ssrf
    return NextResponse.rewrite(link.query.target);
}

export const errNextLookalike = async (err, next) => {
    // ok: vygl.typescript.nextjs.response-rewrite-ssrf
    return NextResponse.rewrite(err.query.target);
};
