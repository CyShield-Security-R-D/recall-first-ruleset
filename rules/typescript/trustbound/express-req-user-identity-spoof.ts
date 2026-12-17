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
