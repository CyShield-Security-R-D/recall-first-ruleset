import Koa from 'koa';
import Router from '@koa/router';
import bodyParser from 'koa-bodyparser';
import session from 'koa-session';

const app = new Koa();
const router = new Router();

app.use(bodyParser());
app.use(session({}, app));

router.post('/login', async (ctx) => {
  // ruleid: vygl.typescript.trustbound.koa-session-trust-boundary
  ctx.session.userId = ctx.request.body.userId;
  ctx.body = { ok: true };
});

router.post('/role', async (ctx) => {
  // ruleid: vygl.typescript.trustbound.koa-session-trust-boundary
  ctx.session.role = ctx.request.body.role;
  ctx.body = { ok: true };
});

router.post('/merge-body', async (ctx) => {
  // ruleid: vygl.typescript.trustbound.koa-session-trust-boundary
  Object.assign(ctx.session, ctx.request.body);
  ctx.body = { ok: true };
});

router.get('/filter', async (ctx) => {
  // ruleid: vygl.typescript.trustbound.koa-session-trust-boundary
  ctx.session.search = ctx.query.q;
  ctx.body = { ok: true };
});

router.post('/cookie-role', async (ctx) => {
  // ruleid: vygl.typescript.trustbound.koa-session-trust-boundary
  ctx.session.role = ctx.cookies.get('role');
  ctx.body = { ok: true };
});

router.post('/safe', async (ctx) => {
  // ok: vygl.typescript.trustbound.koa-session-trust-boundary
  ctx.session.step = 'logged-in';
  ctx.body = { ok: true };
});

// Safe — schema-validated (zod) before storing in the session
router.post('/safe-validated', async (ctx) => {
  const data = loginSchema.parse(ctx.request.body);
  // ok: vygl.typescript.trustbound.koa-session-trust-boundary
  ctx.session.userId = data.userId;
  ctx.body = { ok: true };
});

// Not a koa handler: restoring a server-built snapshot in a two-arg utility.
// The old unanchored rule flagged this because `snap.query.q` matched the
// free-metavariable source $CTX.query.$F.
export function restoreSearch(snap: SessionSnapshot, extra: unknown, marker: unknown) {
  // ok: vygl.typescript.trustbound.koa-session-trust-boundary
  snap.session.search = snap.query.q;
}

// One-parameter iterator callback: the element is not a Koa context.
export function iteratorCallbackLookalike(visits: any[]) {
  visits.forEach((visit) => {
    // ok: vygl.typescript.trustbound.koa-session-trust-boundary
    visit.session.lastQuery = visit.query.q;
  });
}

// The context under another name is still a Koa context when it is typed as one or
// when the callback is registered inline on the app/router.
declare const lookalikeKoaRouter: any;
lookalikeKoaRouter.post('/short', async (c) => {
  // ruleid: vygl.typescript.trustbound.koa-session-trust-boundary
  c.session.role = c.query.role;
});

export async function typedKoaHandler(k: Koa.Context, n: Koa.Next) {
  // ruleid: vygl.typescript.trustbound.koa-session-trust-boundary
  k.session.role = k.request.body.role;
}

export async function prefixedKoaHandler(koaCtx) {
  // ruleid: vygl.typescript.trustbound.koa-session-trust-boundary
  koaCtx.session.role = koaCtx.query.role;
}
