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
