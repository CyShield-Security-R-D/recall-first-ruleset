const cors = require('@koa/cors');

// ruleid: vygl.javascript.koa.cors-allow-all-credentials
app.use(cors({ origin: '*', credentials: true }));

// ruleid: vygl.javascript.koa.cors-allow-all-credentials
app.use(cors({ origin: true, credentials: true }));

// ok: vygl.javascript.koa.cors-allow-all-credentials
app.use(cors({ origin: 'https://app.example.com', credentials: true }));

const ALLOWED_ORIGINS = ['https://app.example.com', 'https://admin.example.com'];

// Mitigated: origin is a function validating the request Origin against an
// explicit allowlist, as the message recommends, while credentials stay on.
// ok: vygl.javascript.koa.cors-allow-all-credentials
app.use(cors({
  origin: (ctx) => (ALLOWED_ORIGINS.includes(ctx.request.header.origin) ? ctx.request.header.origin : ''),
  credentials: true,
}));
