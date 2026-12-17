import express from 'express';
import session from 'express-session';

const app = express();
app.use(express.json());
app.use(session({ secret: 'x', resave: false, saveUninitialized: false }));

app.post('/login', (req, res) => {
  // ruleid: vygl.typescript.trustbound.express-session-trust-boundary
  req.session.userId = req.body.userId;
  res.json({ ok: true });
});

app.post('/elevate', (req, res) => {
  // ruleid: vygl.typescript.trustbound.express-session-trust-boundary
  req.session.role = req.body.role;
  res.json({ ok: true });
});

app.post('/merge', (req, res) => {
  // ruleid: vygl.typescript.trustbound.express-session-trust-boundary
  Object.assign(req.session, req.body);
  res.json({ ok: true });
});

app.post('/header-id', (req, res) => {
  // ruleid: vygl.typescript.trustbound.express-session-trust-boundary
  req.session.tenantId = req.headers['x-tenant-id'];
  res.json({ ok: true });
});

app.post('/query-flag', (req, res) => {
  // ruleid: vygl.typescript.trustbound.express-session-trust-boundary
  req.session.isAdmin = req.query.admin;
  res.json({ ok: true });
});

app.post('/safe-const', (_req, res) => {
  // constant value — not from request
  // ok: vygl.typescript.trustbound.express-session-trust-boundary
  req.session.step = 'authenticated';
  res.json({ ok: true });
});

app.post('/safe-csrf', (req, res) => {
  // ok: vygl.typescript.trustbound.express-session-trust-boundary
  req.session.csrfToken = crypto.randomBytes(32).toString('hex');
  res.json({ ok: true });
});

// Schema-validated input (zod) — taint cleared by the validator
app.post('/safe-validated', (req, res) => {
  const data = loginSchema.parse(req.body);
  // ok: vygl.typescript.trustbound.express-session-trust-boundary
  req.session.userId = data.userId;
  res.json({ ok: true });
});

// Not a request handler: a queue consumer restoring a server-built snapshot.
// The old unanchored rule flagged this because `snap.body.userId` matched the
// free-metavariable source $REQ.body.$F.
export function restoreSnapshot(snap: SessionSnapshot) {
  // ok: vygl.typescript.trustbound.express-session-trust-boundary
  snap.session.userId = snap.body.userId;
}

// Array/iterator callback: an element that merely has `.body`/`.query`/`.params`
// field is not an HTTP request (the handler anchor is name-bound, not arity-bound).
export function iteratorCallbackLookalike(comments: any[]) {
  return comments.map((comment, index) => {
    // ok: vygl.typescript.trustbound.express-session-trust-boundary
    comment.session.userId = comment.body.userId;
  });
}

// A callback registered inline on a router verb is a request handler whatever its
// parameters are called.
declare const lookalikeRouter: any;
lookalikeRouter.post('/lookalike', (comment, index) => {
    // ruleid: vygl.typescript.trustbound.express-session-trust-boundary
    comment.session.userId = comment.body.userId;
});

// TypeScript: a first parameter typed as an HTTP request is a request whatever it
// is called; a parameter of an unrelated type is not.
export async function typedRequestLookalike(comment: Request, index: Response) {
    // ruleid: vygl.typescript.trustbound.express-session-trust-boundary
    comment.session.userId = comment.body.userId;
}

export async function typedOtherLookalike(comment: ReviewComment, index: number) {
    // ok: vygl.typescript.trustbound.express-session-trust-boundary
    comment.session.userId = comment.body.userId;
}

// A handler is also recognised by a conventional response parameter name, an Express
// `next` parameter, a handler-typed binding, or a wrapper passed to a router verb.
export async function resNamedLookalike(comment, res) {
    // ruleid: vygl.typescript.trustbound.express-session-trust-boundary
    comment.session.userId = comment.body.userId;
}

export const nextNamedLookalike = async (comment, index, next) => {
    // ruleid: vygl.typescript.trustbound.express-session-trust-boundary
    comment.session.userId = comment.body.userId;
};

export const handlerTypedLookalike: RequestHandler = async (comment, index) => {
    // ruleid: vygl.typescript.trustbound.express-session-trust-boundary
    comment.session.userId = comment.body.userId;
};

lookalikeRouter.get('/wrapped', asyncWrap(async (comment, index) => {
    // ruleid: vygl.typescript.trustbound.express-session-trust-boundary
    comment.session.userId = comment.body.userId;
}));

// ... but a two-parameter function of an unrelated type, or an (err, res) client
// callback, is not a request handler.
export const comparatorTypedLookalike: Comparator = (comment, index) => {
    // ok: vygl.typescript.trustbound.express-session-trust-boundary
    comment.session.userId = comment.body.userId;
};

// A project request type (`RequestWithUser`, `TypedRequestBody<T>`) is an HTTP request as
// well, and so is the first parameter of a Koa-style `(c, next)` middleware ...
export async function projectRequestTypeLookalike(comment: RequestWithUser, index: number) {
    // ruleid: vygl.typescript.trustbound.express-session-trust-boundary
    comment.session.userId = comment.body.userId;
}

export const nextSecondLookalike = async (comment, next) => {
    // ruleid: vygl.typescript.trustbound.express-session-trust-boundary
    comment.session.userId = comment.body.userId;
};

// ... but an outgoing `RequestOptions` object or an `(err, next)` continuation is not.
export async function requestOptionsLookalike(comment: RequestOptions, index: number) {
    // ok: vygl.typescript.trustbound.express-session-trust-boundary
    comment.session.userId = comment.body.userId;
}

export const errNextLookalike = async (err, next) => {
    // ok: vygl.typescript.trustbound.express-session-trust-boundary
    err.session.userId = err.body.userId;
};
