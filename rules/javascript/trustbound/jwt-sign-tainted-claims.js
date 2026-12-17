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

// Arity alone does not make a callback an HTTP handler: the first parameter of
// this collection callback merely has request-shaped property names.
function vyglNotARequestHandler(records) {
  records.forEach(async (record, index) => {
    // ok: vygl.javascript.trustbound.jwt-sign-tainted-claims
    const token = jwt.sign(record.body, SECRET, { expiresIn: "1h" });
  });
}

// `.sign()` on a receiver that is not a JWT library is not a token mint.
app.post("/sign-doc", (req, res) => {
  // ok: vygl.javascript.trustbound.jwt-sign-tainted-claims
  const sig = signer.sign(req.body.document);
  res.json({ sig });
});

// jsonwebtoken options become claims (subject -> sub, audience -> aud,
// expiresIn -> exp): request data there crosses the same trust boundary.
app.post("/sign-opts", (req, res) => {
  // ruleid: vygl.javascript.trustbound.jwt-sign-tainted-claims
  const token = jwt.sign({ scope: "user" }, SECRET, { subject: req.body.sub, expiresIn: req.query.ttl });
  // request data that only reaches the completion callback's closure is not a claim
  // ok: vygl.javascript.trustbound.jwt-sign-tainted-claims
  jwt.sign({ sub: CURRENT_USER_ID }, SECRET, { expiresIn: "1h" }, (err, t) => res.json({ t, echo: req.query.echo }));
  res.json({ token });
});

// AWS-Lambda-style handler: the request arrives as `event`, next to `context`.
exports.vyglLambdaHandler = async (event, context) => {
  // ruleid: vygl.javascript.trustbound.jwt-sign-tainted-claims
  const token = jwt.sign(event.body, SECRET, { expiresIn: "1h" });
  context.json({ token });
};

// A collection callback over records that are merely called `event` is not a handler.
function vyglNotALambdaHandler(calendarEvents) {
  calendarEvents.forEach(async (event, index) => {
  // ok: vygl.javascript.trustbound.jwt-sign-tainted-claims
  const token = jwt.sign(event.body, SECRET, { expiresIn: "1h" });
  context.json({ token });
  });
}

// --- precision audit (ownership) ---
// From here on the file loads a @nestjs package: token minting in NestJS code is
// reported by vygl.javascript.trustbound.nestjs-session-taint, not twice.
const { Injectable } = require("@nestjs/common");
function vyglNestLogin(req, res) {
  // ok: vygl.javascript.trustbound.jwt-sign-tainted-claims
  return jwt.sign({ sub: req.body.userId }, SECRET);
}
