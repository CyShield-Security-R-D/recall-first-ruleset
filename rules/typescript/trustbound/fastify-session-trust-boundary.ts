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
