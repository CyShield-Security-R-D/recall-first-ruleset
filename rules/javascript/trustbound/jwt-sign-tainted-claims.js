const jwt = require("jsonwebtoken");
const { z } = require("zod");

const SECRET = process.env.JWT_SECRET;

// ---- sink: sign entire req.body as JWT payload ----
function loginHandler(req, res) {
  // ruleid: vygl.javascript.trustbound.jwt-sign-tainted-claims
  const token = jwt.sign(req.body, SECRET, { expiresIn: "1h" });
  res.json({ token });
}

// ---- sink: spread req.body into payload (role/isAdmin poisoning) ----
function loginHandler2(req, res) {
  // ruleid: vygl.javascript.trustbound.jwt-sign-tainted-claims
  const token = jwt.sign({ ...req.body, iss: "myapp" }, SECRET, { expiresIn: "1h" });
  res.json({ token });
}

// ---- sink: individual tainted field placed into claims ----
function loginHandler3(req, res) {
  // ruleid: vygl.javascript.trustbound.jwt-sign-tainted-claims
  const token = jwt.sign({ sub: req.body.userId, role: req.body.role }, SECRET);
  res.json({ token });
}

// ---- sink: tainted value from query param ----
function tokenRefresh(req, res) {
  // ruleid: vygl.javascript.trustbound.jwt-sign-tainted-claims
  const token = jwt.sign({ plan: req.query.plan }, SECRET);
  res.json({ token });
}

// ---- sink: tainted value from request params ----
function impersonateHandler(req, res) {
  // ruleid: vygl.javascript.trustbound.jwt-sign-tainted-claims
  const token = jwt.sign({ sub: req.params.userId }, SECRET);
  res.json({ token });
}

// ---- sink: header value in claims ----
function headerClaims(req, res) {
  // ruleid: vygl.javascript.trustbound.jwt-sign-tainted-claims
  const token = jwt.sign({ tenant: req.headers["x-tenant-id"] }, SECRET);
  res.json({ token });
}

// ---- ok: `.body` read on a non-request object (not the handler req param) — anchored source binds $REQ to req ----
function importClaims(req, res) {
  const snapshot = loadSnapshot();
  // ok: vygl.javascript.trustbound.jwt-sign-tainted-claims
  const token = jwt.sign({ sub: snapshot.body.userId }, SECRET);
  res.json({ token });
}

// ---- ok: payload built entirely from DB-sourced user, no req.* taint ----
async function safeLogin(req, res) {
  const user = await db.findVerifiedUser(AUTHENTICATED_ID);
  // ok: vygl.javascript.trustbound.jwt-sign-tainted-claims
  const token = jwt.sign({ sub: user.id, role: user.role, email: user.email }, SECRET, { expiresIn: "1h" });
  res.json({ token });
}

// ---- ok: Zod-validated before signing ----
const claimsSchema = z.object({ userId: z.string().uuid() });
async function safeLogin2(req, res) {
  const parsed = claimsSchema.parse(req.body);
  const user = await db.findUserById(parsed.userId);
  // ok: vygl.javascript.trustbound.jwt-sign-tainted-claims
  const token = jwt.sign({ sub: user.id, role: user.role }, SECRET, { expiresIn: "1h" });
  res.json({ token });
}
