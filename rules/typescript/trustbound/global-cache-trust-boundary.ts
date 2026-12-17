import express from 'express';
import NodeCache from 'node-cache';

const app = express();
app.use(express.json());
const cache = new NodeCache();
const userCache = new Map<string, any>();

// app.locals poisoning from body
app.post('/config', (req, res) => {
  // ruleid: vygl.typescript.trustbound.global-cache-trust-boundary
  app.locals.theme = req.body.theme;
  res.json({ ok: true });
});

// app.set from query
app.get('/set-setting', (req, res) => {
  // ruleid: vygl.typescript.trustbound.global-cache-trust-boundary
  app.set('feature', req.query.flag);
  res.json({ ok: true });
});

// node-cache: cache.set from body — cross-tenant poisoning
app.post('/cache-user', (req, res) => {
  const key = req.body.userId;
  // ruleid: vygl.typescript.trustbound.global-cache-trust-boundary
  cache.set(key, req.body.profile);
  res.json({ ok: true });
});

// Map: set from request params — global map poisoning
app.post('/map-user', (req, res) => {
  // ruleid: vygl.typescript.trustbound.global-cache-trust-boundary
  userCache.set(req.params.id, req.body);
  res.json({ ok: true });
});

// global property from headers
app.use((req, res, next) => {
  // ruleid: vygl.typescript.trustbound.global-cache-trust-boundary
  global.currentTenant = req.headers['x-tenant'];
  next();
});

// app.locals with constant value — safe
app.get('/safe-version', (_req, res) => {
  // ok: vygl.typescript.trustbound.global-cache-trust-boundary
  app.locals.version = '2.0.0';
  res.json({ ok: true });
});

// Safe — schema-validated (zod) before entering the shared cache
app.post('/safe-validated-cache', (req, res) => {
  const profile = profileSchema.parse(req.body);
  // ok: vygl.typescript.trustbound.global-cache-trust-boundary
  userCache.set(profile.id, profile);
  res.json({ ok: true });
});

// Not a request handler: startup code seeding the cache from a config object.
// The old unanchored rule flagged this because `cfg.body.defaults` matched
// the free-metavariable source $REQ.body.$F.
export function seedCache(cfg: BootstrapConfig) {
  // ok: vygl.typescript.trustbound.global-cache-trust-boundary
  cache.set('defaults', cfg.body.defaults);
}
