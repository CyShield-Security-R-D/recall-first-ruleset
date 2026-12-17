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
