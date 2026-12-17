import express from 'express';

const app = express();
app.use(express.json());

// Direct req.user assignment from body
app.post('/impersonate', (req, res) => {
  // ruleid: vygl.typescript.trustbound.express-req-user-identity-spoof
  req.user = req.body.user;
  res.json({ ok: true });
});

// req.user property from body field
app.post('/set-role', (req, res) => {
  // ruleid: vygl.typescript.trustbound.express-req-user-identity-spoof
  req.user.role = req.body.role;
  res.json({ ok: true });
});

// res.locals from query
app.get('/locals-user', (req, res) => {
  // ruleid: vygl.typescript.trustbound.express-req-user-identity-spoof
  res.locals.user = req.query.uid;
  res.json({ ok: true });
});

// res.locals from header
app.use((req, res, next) => {
  // ruleid: vygl.typescript.trustbound.express-req-user-identity-spoof
  res.locals.tenantId = req.headers['x-tenant-id'];
  next();
});

// Object.assign into req.user from body
app.post('/merge-user', (req, res) => {
  // ruleid: vygl.typescript.trustbound.express-req-user-identity-spoof
  Object.assign(req.user, req.body);
  res.json({ ok: true });
});

// Object.assign into res.locals from body
app.post('/merge-locals', (req, res) => {
  // ruleid: vygl.typescript.trustbound.express-req-user-identity-spoof
  Object.assign(res.locals, req.body);
  res.json({ ok: true });
});

// Safe — constant value
app.use((req, res, next) => {
  // ok: vygl.typescript.trustbound.express-req-user-identity-spoof
  res.locals.appVersion = '1.0.0';
  next();
});

// Safe — schema-validated (zod) before it reaches the identity context
app.post('/validated-user', (req, res) => {
  const profile = profileSchema.parse(req.body);
  // ok: vygl.typescript.trustbound.express-req-user-identity-spoof
  req.user = profile;
  res.json({ ok: true });
});

// Not a request handler: worker mapping a server-built job payload. The old
// unanchored rule flagged this because `job.body.user` matched $REQ.body.$F.
export function applyJob(job: JobEnvelope) {
  // ok: vygl.typescript.trustbound.express-req-user-identity-spoof
  job.user = job.body.user;
}

// Array/iterator callback: an element that merely has `.body`/`.query`/`.params`
// field is not an HTTP request (the handler anchor is name-bound, not arity-bound).
export function iteratorCallbackLookalike(comments: any[]) {
  return comments.map((comment, index) => {
    // ok: vygl.typescript.trustbound.express-req-user-identity-spoof
    comment.user = comment.body.user;
  });
}

// A callback registered inline on a router verb is a request handler whatever its
// parameters are called.
declare const lookalikeRouter: any;
lookalikeRouter.post('/lookalike', (comment, index) => {
    // ruleid: vygl.typescript.trustbound.express-req-user-identity-spoof
    comment.user = comment.body.user;
});

// TypeScript: a first parameter typed as an HTTP request is a request whatever it
// is called; a parameter of an unrelated type is not.
export async function typedRequestLookalike(comment: Request, index: Response) {
    // ruleid: vygl.typescript.trustbound.express-req-user-identity-spoof
    comment.user = comment.body.user;
}

export async function typedOtherLookalike(comment: ReviewComment, index: number) {
    // ok: vygl.typescript.trustbound.express-req-user-identity-spoof
    comment.user = comment.body.user;
}

// A handler is also recognised by a conventional response parameter name, an Express
// `next` parameter, a handler-typed binding, or a wrapper passed to a router verb.
export async function resNamedLookalike(comment, res) {
    // ruleid: vygl.typescript.trustbound.express-req-user-identity-spoof
    comment.user = comment.body.user;
}

export const nextNamedLookalike = async (comment, index, next) => {
    // ruleid: vygl.typescript.trustbound.express-req-user-identity-spoof
    comment.user = comment.body.user;
};

export const handlerTypedLookalike: RequestHandler = async (comment, index) => {
    // ruleid: vygl.typescript.trustbound.express-req-user-identity-spoof
    comment.user = comment.body.user;
};

lookalikeRouter.get('/wrapped', asyncWrap(async (comment, index) => {
    // ruleid: vygl.typescript.trustbound.express-req-user-identity-spoof
    comment.user = comment.body.user;
}));

// ... but a two-parameter function of an unrelated type, or an (err, res) client
// callback, is not a request handler.
export const comparatorTypedLookalike: Comparator = (comment, index) => {
    // ok: vygl.typescript.trustbound.express-req-user-identity-spoof
    comment.user = comment.body.user;
};

// A project request type (`RequestWithUser`, `TypedRequestBody<T>`) is an HTTP request as
// well, and so is the first parameter of a Koa-style `(c, next)` middleware ...
export async function projectRequestTypeLookalike(comment: RequestWithUser, index: number) {
    // ruleid: vygl.typescript.trustbound.express-req-user-identity-spoof
    comment.user = comment.body.user;
}

export const nextSecondLookalike = async (comment, next) => {
    // ruleid: vygl.typescript.trustbound.express-req-user-identity-spoof
    comment.user = comment.body.user;
};

// ... but an outgoing `RequestOptions` object or an `(err, next)` continuation is not.
export async function requestOptionsLookalike(comment: RequestOptions, index: number) {
    // ok: vygl.typescript.trustbound.express-req-user-identity-spoof
    comment.user = comment.body.user;
}

export const errNextLookalike = async (err, next) => {
    // ok: vygl.typescript.trustbound.express-req-user-identity-spoof
    err.user = err.body.user;
};
