import express from 'express';
import jwt from 'jsonwebtoken';
import { SignJWT } from 'jose';

const app = express();
app.use(express.json());
const SECRET = 'secret-key';

// jwt.sign with body as payload
app.post('/token', (req, res) => {
  const payload = req.body;
  // ruleid: vygl.typescript.trustbound.jwt-claims-trust-boundary
  const token = jwt.sign(payload, SECRET);
  res.json({ token });
});

// Spread body into claims
app.post('/token-spread', (req, res) => {
  const claims = { ...req.body, iss: 'myapp' };
  // ruleid: vygl.typescript.trustbound.jwt-claims-trust-boundary
  const token = jwt.sign(claims, SECRET);
  res.json({ token });
});

// role from query into JWT
app.get('/token-role', (req, res) => {
  const payload = { sub: 'user', role: req.query.role };
  // ruleid: vygl.typescript.trustbound.jwt-claims-trust-boundary
  const token = jwt.sign(payload, SECRET);
  res.json({ token });
});

// jose SignJWT with body-derived payload
app.post('/jose-token', async (req, res) => {
  const payload = { sub: req.body.userId, role: req.body.role };
  // ruleid: vygl.typescript.trustbound.jwt-claims-trust-boundary
  const token = await new SignJWT(payload)
    .setProtectedHeader({ alg: 'HS256' })
    .sign(new TextEncoder().encode(SECRET));
  res.json({ token });
});

// header into claims
app.post('/header-claim', (req, res) => {
  const claims = { sub: req.headers['x-user-id'] as string };
  // ruleid: vygl.typescript.trustbound.jwt-claims-trust-boundary
  const token = jwt.sign(claims, SECRET);
  res.json({ token });
});

// Safe: constant payload, no request data
app.post('/safe-token', (_req, res) => {
  // ok: vygl.typescript.trustbound.jwt-claims-trust-boundary
  const token = jwt.sign({ sub: 'server-issued', role: 'viewer' }, SECRET);
  res.json({ token });
});

// Safe: schema-validated (zod) claims — taint cleared by the validator
app.post('/safe-validated-token', (req, res) => {
  const claims = claimsSchema.parse(req.body);
  // ok: vygl.typescript.trustbound.jwt-claims-trust-boundary
  const token = jwt.sign(claims, SECRET);
  res.json({ token });
});

// Not a request handler: signing a server-built service payload. The old
// unanchored rule flagged this because `job.body.claims` matched $REQ.body.$F.
export function signJobToken(job: JobEnvelope) {
  // ok: vygl.typescript.trustbound.jwt-claims-trust-boundary
  return jwt.sign(job.body.claims, SECRET);
}

// Array/iterator callback: an element that merely has `.body`/`.query`/`.params`
// field is not an HTTP request (the handler anchor is name-bound, not arity-bound).
export function iteratorCallbackLookalike(comments: any[]) {
  return comments.map((comment, index) => {
    const payload = comment.body;
    // ok: vygl.typescript.trustbound.jwt-claims-trust-boundary
    const token = jwt.sign(payload, SECRET);
  });
}

// A callback registered inline on a router verb is a request handler whatever its
// parameters are called.
declare const lookalikeRouter: any;
lookalikeRouter.post('/lookalike', (comment, index) => {
    const payload = comment.body;
    // ruleid: vygl.typescript.trustbound.jwt-claims-trust-boundary
    const token = jwt.sign(payload, SECRET);
});

declare const signer: any;
declare const tokenService: any;

// `.sign(...)` on a request signer / crypto object is not JWT issuance.
app.post('/webhook-forward', (req, res) => {
  // ok: vygl.typescript.trustbound.jwt-claims-trust-boundary
  const signature = signer.sign(req.body);
  res.json({ signature });
});

app.post('/issue', (req, res) => {
  // ruleid: vygl.typescript.trustbound.jwt-claims-trust-boundary
  const token = tokenService.sign(req.body);
  res.json({ token });
});

// TypeScript: a first parameter typed as an HTTP request is a request whatever it
// is called; a parameter of an unrelated type is not.
export async function typedRequestLookalike(comment: Request, index: Response) {
    const payload = comment.body;
    // ruleid: vygl.typescript.trustbound.jwt-claims-trust-boundary
    const token = jwt.sign(payload, SECRET);
}

export async function typedOtherLookalike(comment: ReviewComment, index: number) {
    const payload = comment.body;
    // ok: vygl.typescript.trustbound.jwt-claims-trust-boundary
    const token = jwt.sign(payload, SECRET);
}

// A handler is also recognised by a conventional response parameter name, an Express
// `next` parameter, a handler-typed binding, or a wrapper passed to a router verb.
export async function resNamedLookalike(comment, res) {
    const payload = comment.body;
    // ruleid: vygl.typescript.trustbound.jwt-claims-trust-boundary
    const token = jwt.sign(payload, SECRET);
}

export const nextNamedLookalike = async (comment, index, next) => {
    const payload = comment.body;
    // ruleid: vygl.typescript.trustbound.jwt-claims-trust-boundary
    const token = jwt.sign(payload, SECRET);
};

export const handlerTypedLookalike: RequestHandler = async (comment, index) => {
    const payload = comment.body;
    // ruleid: vygl.typescript.trustbound.jwt-claims-trust-boundary
    const token = jwt.sign(payload, SECRET);
};

lookalikeRouter.get('/wrapped', asyncWrap(async (comment, index) => {
    const payload = comment.body;
    // ruleid: vygl.typescript.trustbound.jwt-claims-trust-boundary
    const token = jwt.sign(payload, SECRET);
}));

// ... but a two-parameter function of an unrelated type, or an (err, res) client
// callback, is not a request handler.
export const comparatorTypedLookalike: Comparator = (comment, index) => {
    const payload = comment.body;
    // ok: vygl.typescript.trustbound.jwt-claims-trust-boundary
    const token = jwt.sign(payload, SECRET);
};

// A token issuer reached through an auth service wrapper is still JWT issuance.
declare const authService: any;
app.post('/auth-service', (req, res) => {
  // ruleid: vygl.typescript.trustbound.jwt-claims-trust-boundary
  const token = authService.sign(req.body);
  res.json({ token });
});

// A claims object written in place is a token payload whatever the issuer is called;
// a crypto signature over request data is not token issuance.
declare const issuer: any;
declare const hmacSigner: any;
app.post('/issuer', (req, res) => {
  // ruleid: vygl.typescript.trustbound.jwt-claims-trust-boundary
  const token = issuer.sign({ sub: req.body.sub, admin: req.body.admin }, SECRET);
  // ok: vygl.typescript.trustbound.jwt-claims-trust-boundary
  const mac = hmacSigner.sign(req.body.data);
  res.json({ token, mac });
});

// A project request type (`RequestWithUser`, `TypedRequestBody<T>`) is an HTTP request as
// well, and so is the first parameter of a Koa-style `(c, next)` middleware ...
export async function projectRequestTypeLookalike(comment: RequestWithUser, index: number) {
    const payload = comment.body;
    // ruleid: vygl.typescript.trustbound.jwt-claims-trust-boundary
    const token = jwt.sign(payload, SECRET);
}

export const nextSecondLookalike = async (comment, next) => {
    const payload = comment.body;
    // ruleid: vygl.typescript.trustbound.jwt-claims-trust-boundary
    const token = jwt.sign(payload, SECRET);
};

// ... but an outgoing `RequestOptions` object or an `(err, next)` continuation is not.
export async function requestOptionsLookalike(comment: RequestOptions, index: number) {
    const payload = comment.body;
    // ok: vygl.typescript.trustbound.jwt-claims-trust-boundary
    const token = jwt.sign(payload, SECRET);
}

export const errNextLookalike = async (err, next) => {
    const payload = err.body;
    // ok: vygl.typescript.trustbound.jwt-claims-trust-boundary
    const token = jwt.sign(payload, SECRET);
};
