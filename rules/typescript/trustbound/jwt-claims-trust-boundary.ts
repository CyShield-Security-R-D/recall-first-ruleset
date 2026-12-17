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
