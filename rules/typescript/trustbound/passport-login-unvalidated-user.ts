import express from 'express';
import passport from 'passport';

const app = express();
app.use(express.json());
app.use(passport.initialize());
app.use(passport.session());

// Directly pass req.body as user to req.login
app.post('/login-body', (req, res) => {
  const userObj = req.body;
  // ruleid: vygl.typescript.trustbound.passport-login-unvalidated-user
  req.login(userObj, (err) => {
    if (err) return res.status(500).json({ err });
    res.json({ ok: true });
  });
});

// Pass body field as user
app.post('/login-field', (req, res) => {
  const fakeUser = { id: req.body.userId, role: req.body.role };
  // ruleid: vygl.typescript.trustbound.passport-login-unvalidated-user
  req.login(fakeUser, (err) => {
    res.json({ ok: !err });
  });
});

// logIn alias
app.post('/login-alias', (req, res) => {
  const u = { id: req.query.id };
  // ruleid: vygl.typescript.trustbound.passport-login-unvalidated-user
  req.logIn(u, (err) => {
    res.json({ ok: !err });
  });
});

// Safe — user comes from DB, not directly from request
app.post('/safe-login', async (req, res) => {
  const dbUser = await db.findByEmailAndPassword('fixed@example.com', 'fixedpassword');
  // ok: vygl.typescript.trustbound.passport-login-unvalidated-user
  req.login(dbUser, (err) => {
    res.json({ ok: !err });
  });
});

// Safe — schema-validated (zod) user object before login
app.post('/safe-validated-login', (req, res) => {
  const candidate = credentialsSchema.parse(req.body);
  // ok: vygl.typescript.trustbound.passport-login-unvalidated-user
  req.login(candidate, (err) => {
    res.json({ ok: !err });
  });
});

// Not a request handler: a test harness logging in a fixture user. The old
// unanchored rule flagged this because `harness.body.user` matched $REQ.body.$F.
export function loginFixture(harness) {
  // ok: vygl.typescript.trustbound.passport-login-unvalidated-user
  harness.login(harness.body.user, () => {});
}

// Array/iterator callback: an element that merely has `.body`/`.query`/`.params`
// field is not an HTTP request (the handler anchor is name-bound, not arity-bound).
export function iteratorCallbackLookalike(accounts: any[]) {
  return accounts.map((account, index) => {
    // ok: vygl.typescript.trustbound.passport-login-unvalidated-user
    account.login(account.body, () => undefined);
    return index;
  });
}

// A callback registered inline on a router verb is a request handler whatever its
// parameters are called.
declare const lookalikeRouter: any;
lookalikeRouter.post('/lookalike', (account, index) => {
    // ruleid: vygl.typescript.trustbound.passport-login-unvalidated-user
    account.login(account.body, () => undefined);
    return index;
});

// TypeScript: a first parameter typed as an HTTP request is a request whatever it
// is called; a parameter of an unrelated type is not.
export async function typedRequestLookalike(account: Request, index: Response) {
    // ruleid: vygl.typescript.trustbound.passport-login-unvalidated-user
    account.login(account.body, () => undefined);
    return index;
}

export async function typedOtherLookalike(account: ReviewComment, index: number) {
    // ok: vygl.typescript.trustbound.passport-login-unvalidated-user
    account.login(account.body, () => undefined);
    return index;
}

// A handler is also recognised by a conventional response parameter name, an Express
// `next` parameter, a handler-typed binding, or a wrapper passed to a router verb.
export async function resNamedLookalike(account, res) {
    // ruleid: vygl.typescript.trustbound.passport-login-unvalidated-user
    account.login(account.body, () => undefined);
    return res;
}

export const nextNamedLookalike = async (account, index, next) => {
    // ruleid: vygl.typescript.trustbound.passport-login-unvalidated-user
    account.login(account.body, () => undefined);
    return index;
};

export const handlerTypedLookalike: RequestHandler = async (account, index) => {
    // ruleid: vygl.typescript.trustbound.passport-login-unvalidated-user
    account.login(account.body, () => undefined);
    return index;
};

lookalikeRouter.get('/wrapped', asyncWrap(async (account, index) => {
    // ruleid: vygl.typescript.trustbound.passport-login-unvalidated-user
    account.login(account.body, () => undefined);
    return index;
}));

// ... but a two-parameter function of an unrelated type, or an (err, res) client
// callback, is not a request handler.
export const comparatorTypedLookalike: Comparator = (account, index) => {
    // ok: vygl.typescript.trustbound.passport-login-unvalidated-user
    account.login(account.body, () => undefined);
    return index;
};

// A project request type (`RequestWithUser`, `TypedRequestBody<T>`) is an HTTP request as
// well, and so is the first parameter of a Koa-style `(c, next)` middleware ...
export async function projectRequestTypeLookalike(account: RequestWithUser, index: number) {
    // ruleid: vygl.typescript.trustbound.passport-login-unvalidated-user
    account.login(account.body, () => undefined);
    return index;
}

export const nextSecondLookalike = async (account, next) => {
    // ruleid: vygl.typescript.trustbound.passport-login-unvalidated-user
    account.login(account.body, () => undefined);
    return index;
};

// ... but an outgoing `RequestOptions` object or an `(err, next)` continuation is not.
export async function requestOptionsLookalike(account: RequestOptions, index: number) {
    // ok: vygl.typescript.trustbound.passport-login-unvalidated-user
    account.login(account.body, () => undefined);
    return index;
}

export const errNextLookalike = async (err, next) => {
    // ok: vygl.typescript.trustbound.passport-login-unvalidated-user
    err.login(err.body, () => undefined);
    return index;
};
