import { redirect } from 'next/navigation';
import { NextRequest, NextResponse } from 'next/server';

export async function GET(request: NextRequest) {
  const next = request.nextUrl.searchParams.get('next') ?? '/';
  // ruleid: vygl.typescript.nextjs.open-redirect
  return NextResponse.redirect(next);
}

export default function Page({ searchParams }: { searchParams: { to: string } }) {
  const to = searchParams.to;
  // ruleid: vygl.typescript.nextjs.open-redirect
  redirect(to);
}

export async function legacyHandler(req: any, res: any) {
  const dest = req.query.dest;
  // ruleid: vygl.typescript.nextjs.open-redirect
  res.redirect(302, dest);
}

export async function safeGet(request: NextRequest) {
  const next = request.nextUrl.searchParams.get('next') ?? '/';
  const safe = next.startsWith('/') && !next.startsWith('//') ? next : '/';
  // ok: vygl.typescript.nextjs.open-redirect
  return NextResponse.redirect(new URL('/dashboard', request.url));
}

// Array/iterator callback: an element that merely has `.body`/`.query`/`.params`
// field is not an HTTP request (the handler anchor is name-bound, not arity-bound).
export function iteratorCallbackLookalike(links: any[]) {
  return links.map((link, index) => {
    // ok: vygl.typescript.nextjs.open-redirect
    return NextResponse.redirect(link.query.next);
  });
}

// A callback registered inline on a router verb is a request handler whatever its
// parameters are called.
declare const lookalikeRouter: any;
lookalikeRouter.post('/lookalike', (link, index) => {
    // ruleid: vygl.typescript.nextjs.open-redirect
    return NextResponse.redirect(link.query.next);
});

// TypeScript: a first parameter typed as an HTTP request is a request whatever it
// is called; a parameter of an unrelated type is not.
export async function typedRequestLookalike(link: Request, index: Response) {
    // ruleid: vygl.typescript.nextjs.open-redirect
    return NextResponse.redirect(link.query.next);
}

export async function typedOtherLookalike(link: ReviewComment, index: number) {
    // ok: vygl.typescript.nextjs.open-redirect
    return NextResponse.redirect(link.query.next);
}

// A handler is also recognised by a conventional response parameter name, an Express
// `next` parameter, a handler-typed binding, or a wrapper passed to a router verb.
export async function resNamedLookalike(link, res) {
    // ruleid: vygl.typescript.nextjs.open-redirect
    return NextResponse.redirect(link.query.next);
}

export const nextNamedLookalike = async (link, index, next) => {
    // ruleid: vygl.typescript.nextjs.open-redirect
    return NextResponse.redirect(link.query.next);
};

export const handlerTypedLookalike: RequestHandler = async (link, index) => {
    // ruleid: vygl.typescript.nextjs.open-redirect
    return NextResponse.redirect(link.query.next);
};

lookalikeRouter.get('/wrapped', asyncWrap(async (link, index) => {
    // ruleid: vygl.typescript.nextjs.open-redirect
    return NextResponse.redirect(link.query.next);
}));

// ... but a two-parameter function of an unrelated type, or an (err, res) client
// callback, is not a request handler.
export const comparatorTypedLookalike: Comparator = (link, index) => {
    // ok: vygl.typescript.nextjs.open-redirect
    return NextResponse.redirect(link.query.next);
};

// A project request type (`RequestWithUser`, `TypedRequestBody<T>`) is an HTTP request as
// well, and so is the first parameter of a Koa-style `(c, next)` middleware ...
export async function projectRequestTypeLookalike(link: RequestWithUser, index: number) {
    // ruleid: vygl.typescript.nextjs.open-redirect
    return NextResponse.redirect(link.query.next);
}

export const nextSecondLookalike = async (link, next) => {
    // ruleid: vygl.typescript.nextjs.open-redirect
    return NextResponse.redirect(link.query.next);
};

// ... but an outgoing `RequestOptions` object or an `(err, next)` continuation is not.
export async function requestOptionsLookalike(link: RequestOptions, index: number) {
    // ok: vygl.typescript.nextjs.open-redirect
    return NextResponse.redirect(link.query.next);
}

export const errNextLookalike = async (err, next) => {
    // ok: vygl.typescript.nextjs.open-redirect
    return NextResponse.redirect(err.query.next);
};
