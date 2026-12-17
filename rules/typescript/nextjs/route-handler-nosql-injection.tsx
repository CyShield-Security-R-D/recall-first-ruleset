import { NextRequest, NextResponse } from 'next/server';
import { getCollection } from '@/lib/mongo';

export async function POST(request: NextRequest) {
  const users = await getCollection('users');
  const body = await request.json();
  // ruleid: vygl.typescript.nextjs.route-handler-nosql-injection
  const user = await users.findOne({ username: body.username, password: body.password });
  return NextResponse.json(user);
}

export async function GET(request: NextRequest) {
  const users = await getCollection('users');
  const filter = request.nextUrl.searchParams.get('filter') ?? '';
  // ruleid: vygl.typescript.nextjs.route-handler-nosql-injection
  const found = await users.find(JSON.parse(filter)).toArray();
  return NextResponse.json(found);
}

export async function legacyHandler(req: any, res: any) {
  const users = await getCollection('users');
  // ruleid: vygl.typescript.nextjs.route-handler-nosql-injection
  const user = await users.findOne(req.body);
  res.json(user);
}

export async function safe(request: NextRequest) {
  const users = await getCollection('users');
  const body = await request.json();
  const username = String(body.username);
  // ok: vygl.typescript.nextjs.route-handler-nosql-injection
  const user = await users.findOne({ username });
  return NextResponse.json(user);
}

// Array/iterator callback: an element that merely has `.body`/`.query`/`.params`
// field is not an HTTP request (the handler anchor is name-bound, not arity-bound).
export function iteratorCallbackLookalike(comments: any[]) {
  return comments.map(async (comment, index) => {
    const users = await getCollection('users');
    // ok: vygl.typescript.nextjs.route-handler-nosql-injection
    const user = await users.findOne(comment.body);
  });
}

// A callback registered inline on a router verb is a request handler whatever its
// parameters are called.
declare const lookalikeRouter: any;
lookalikeRouter.post('/lookalike', async (comment, index) => {
    const users = await getCollection('users');
    // ruleid: vygl.typescript.nextjs.route-handler-nosql-injection
    const user = await users.findOne(comment.body);
});

const FEATURES: { key: string }[] = [];

export async function PATCH(request: NextRequest) {
  // Array.prototype.find with a predicate reading request data is not a Mongo filter.
  // ok: vygl.typescript.nextjs.route-handler-nosql-injection
  const feature = FEATURES.find((f) => f.key === request.nextUrl.searchParams.get('key'));
  return NextResponse.json(feature);
}

// TypeScript: a first parameter typed as an HTTP request is a request whatever it
// is called; a parameter of an unrelated type is not.
export async function typedRequestLookalike(comment: Request, index: Response) {
    const users = await getCollection('users');
    // ruleid: vygl.typescript.nextjs.route-handler-nosql-injection
    const user = await users.findOne(comment.body);
}

export async function typedOtherLookalike(comment: ReviewComment, index: number) {
    const users = await getCollection('users');
    // ok: vygl.typescript.nextjs.route-handler-nosql-injection
    const user = await users.findOne(comment.body);
}

// A handler is also recognised by a conventional response parameter name, an Express
// `next` parameter, a handler-typed binding, or a wrapper passed to a router verb.
export async function resNamedLookalike(comment, res) {
    const users = await getCollection('users');
    // ruleid: vygl.typescript.nextjs.route-handler-nosql-injection
    const user = await users.findOne(comment.body);
}

export const nextNamedLookalike = async (comment, index, next) => {
    const users = await getCollection('users');
    // ruleid: vygl.typescript.nextjs.route-handler-nosql-injection
    const user = await users.findOne(comment.body);
};

export const handlerTypedLookalike: RequestHandler = async (comment, index) => {
    const users = await getCollection('users');
    // ruleid: vygl.typescript.nextjs.route-handler-nosql-injection
    const user = await users.findOne(comment.body);
};

lookalikeRouter.get('/wrapped', asyncWrap(async (comment, index) => {
    const users = await getCollection('users');
    // ruleid: vygl.typescript.nextjs.route-handler-nosql-injection
    const user = await users.findOne(comment.body);
}));

// ... but a two-parameter function of an unrelated type, or an (err, res) client
// callback, is not a request handler.
export const comparatorTypedLookalike: Comparator = (comment, index) => {
    const users = await getCollection('users');
    // ok: vygl.typescript.nextjs.route-handler-nosql-injection
    const user = await users.findOne(comment.body);
};

// A project request type (`RequestWithUser`, `TypedRequestBody<T>`) is an HTTP request as
// well, and so is the first parameter of a Koa-style `(c, next)` middleware ...
export async function projectRequestTypeLookalike(comment: RequestWithUser, index: number) {
    const users = await getCollection('users');
    // ruleid: vygl.typescript.nextjs.route-handler-nosql-injection
    const user = await users.findOne(comment.body);
}

export const nextSecondLookalike = async (comment, next) => {
    const users = await getCollection('users');
    // ruleid: vygl.typescript.nextjs.route-handler-nosql-injection
    const user = await users.findOne(comment.body);
};

// ... but an outgoing `RequestOptions` object or an `(err, next)` continuation is not.
export async function requestOptionsLookalike(comment: RequestOptions, index: number) {
    const users = await getCollection('users');
    // ok: vygl.typescript.nextjs.route-handler-nosql-injection
    const user = await users.findOne(comment.body);
}

export const errNextLookalike = async (err, next) => {
    const users = await getCollection('users');
    // ok: vygl.typescript.nextjs.route-handler-nosql-injection
    const user = await users.findOne(err.body);
};
