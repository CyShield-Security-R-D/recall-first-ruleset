import Fastify from 'fastify';
import fastifySession from '@fastify/session';
import fastifyCookie from '@fastify/cookie';

const app = Fastify();
app.register(fastifyCookie);
app.register(fastifySession, { secret: 'supersecretkey1234567890' });

app.post('/login', async (request, reply) => {
  // ruleid: vygl.typescript.trustbound.fastify-session-trust-boundary
  request.session.userId = request.body.userId;
  return { ok: true };
});

app.post('/role', async (request, reply) => {
  // ruleid: vygl.typescript.trustbound.fastify-session-trust-boundary
  request.session.role = request.body.role;
  return { ok: true };
});

app.get('/filter', async (request, reply) => {
  // ruleid: vygl.typescript.trustbound.fastify-session-trust-boundary
  request.session.lastSearch = request.query.q;
  return { ok: true };
});

app.post('/set-key', async (request, reply) => {
  // ruleid: vygl.typescript.trustbound.fastify-session-trust-boundary
  request.session.set('isAdmin', request.body.isAdmin);
  return { ok: true };
});

app.post('/merge', async (request, reply) => {
  // ruleid: vygl.typescript.trustbound.fastify-session-trust-boundary
  Object.assign(request.session, request.body);
  return { ok: true };
});

app.post('/header-tenant', async (request, reply) => {
  // ruleid: vygl.typescript.trustbound.fastify-session-trust-boundary
  request.session.tenantId = request.headers['x-tenant-id'];
  return { ok: true };
});

app.post('/safe', async (request, reply) => {
  // ok: vygl.typescript.trustbound.fastify-session-trust-boundary
  request.session.authenticated = true;
  return { ok: true };
});

// Safe — schema-validated (zod) before storing in the session
app.post('/safe-validated', async (request, reply) => {
  const data = signupSchema.parse(request.body);
  // ok: vygl.typescript.trustbound.fastify-session-trust-boundary
  request.session.userId = data.userId;
  return { ok: true };
});

// Not a request handler: replaying a server-built session snapshot. The old
// unanchored rule flagged this because `snap.body.userId` matched $REQ.body.$F.
export function replaySnapshot(snap: SessionSnapshot) {
  // ok: vygl.typescript.trustbound.fastify-session-trust-boundary
  snap.session.userId = snap.body.userId;
}

// Array/iterator callback: an element that merely has `.body`/`.query`/`.params`
// field is not an HTTP request (the handler anchor is name-bound, not arity-bound).
export function iteratorCallbackLookalike(messages: any[]) {
  return messages.map((message, index) => {
    // ok: vygl.typescript.trustbound.fastify-session-trust-boundary
    message.session.lastBody = message.body.text;
    return message;
  });
}

// A callback registered inline on a router verb is a request handler whatever its
// parameters are called.
declare const lookalikeRouter: any;
lookalikeRouter.post('/lookalike', (message, index) => {
    // ruleid: vygl.typescript.trustbound.fastify-session-trust-boundary
    message.session.lastBody = message.body.text;
    return message;
});

// TypeScript: a first parameter typed as an HTTP request is a request whatever it
// is called; a parameter of an unrelated type is not.
export async function typedRequestLookalike(message: Request, index: Response) {
    // ruleid: vygl.typescript.trustbound.fastify-session-trust-boundary
    message.session.lastBody = message.body.text;
    return message;
}

export async function typedOtherLookalike(message: ReviewComment, index: number) {
    // ok: vygl.typescript.trustbound.fastify-session-trust-boundary
    message.session.lastBody = message.body.text;
    return message;
}

// A handler is also recognised by a conventional response parameter name, an Express
// `next` parameter, a handler-typed binding, or a wrapper passed to a router verb.
export async function resNamedLookalike(message, res) {
    // ruleid: vygl.typescript.trustbound.fastify-session-trust-boundary
    message.session.lastBody = message.body.text;
    return message;
}

export const nextNamedLookalike = async (message, index, next) => {
    // ruleid: vygl.typescript.trustbound.fastify-session-trust-boundary
    message.session.lastBody = message.body.text;
    return message;
};

export const handlerTypedLookalike: RequestHandler = async (message, index) => {
    // ruleid: vygl.typescript.trustbound.fastify-session-trust-boundary
    message.session.lastBody = message.body.text;
    return message;
};

lookalikeRouter.get('/wrapped', asyncWrap(async (message, index) => {
    // ruleid: vygl.typescript.trustbound.fastify-session-trust-boundary
    message.session.lastBody = message.body.text;
    return message;
}));

// ... but a two-parameter function of an unrelated type, or an (err, res) client
// callback, is not a request handler.
export const comparatorTypedLookalike: Comparator = (message, index) => {
    // ok: vygl.typescript.trustbound.fastify-session-trust-boundary
    message.session.lastBody = message.body.text;
    return message;
};

// A project request type (`RequestWithUser`, `TypedRequestBody<T>`) is an HTTP request as
// well, and so is the first parameter of a Koa-style `(c, next)` middleware ...
export async function projectRequestTypeLookalike(message: RequestWithUser, index: number) {
    // ruleid: vygl.typescript.trustbound.fastify-session-trust-boundary
    message.session.lastBody = message.body.text;
    return message;
}

export const nextSecondLookalike = async (message, next) => {
    // ruleid: vygl.typescript.trustbound.fastify-session-trust-boundary
    message.session.lastBody = message.body.text;
    return message;
};

// ... but an outgoing `RequestOptions` object or an `(err, next)` continuation is not.
export async function requestOptionsLookalike(message: RequestOptions, index: number) {
    // ok: vygl.typescript.trustbound.fastify-session-trust-boundary
    message.session.lastBody = message.body.text;
    return message;
}

export const errNextLookalike = async (err, next) => {
    // ok: vygl.typescript.trustbound.fastify-session-trust-boundary
    err.session.lastBody = err.body.text;
    return err;
};
