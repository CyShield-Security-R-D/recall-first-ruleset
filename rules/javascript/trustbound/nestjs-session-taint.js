// NestJS trust boundary violation patterns (JavaScript mode)
// (NestJS controller code: the file loads a @nestjs package)
const { Controller, Post, Session } = require("@nestjs/common");
// NestJS compiles to JavaScript; patterns use req.body/req.query from @Req()

const jwt = require("jsonwebtoken");
const SECRET = process.env.JWT_SECRET;

// ---- sink: session property assignment from req.body ----
function loginController(req, session) {
  // ruleid: vygl.javascript.trustbound.nestjs-session-taint
  session.userId = req.body.userId;
}

// ---- sink: session.set() from req.body ----
function profileController(req, session) {
  // ruleid: vygl.javascript.trustbound.nestjs-session-taint
  session.set("role", req.body.role);
}

// ---- sink: Object.assign session from body ----
function mergeController(req, session) {
  // ruleid: vygl.javascript.trustbound.nestjs-session-taint
  Object.assign(session, req.body);
}

// ---- sink: JWT sign from req.body claims ----
function tokenController(req, res) {
  // ruleid: vygl.javascript.trustbound.nestjs-session-taint
  return jwt.sign({ sub: req.body.userId, role: req.body.role }, SECRET);
}

// ---- sink: jwtService.sign from body (NestJS JwtService) ----
function jwtServiceController(req, jwtService) {
  // ruleid: vygl.javascript.trustbound.nestjs-session-taint
  return jwtService.sign({ sub: req.body.sub, permissions: req.body.permissions });
}

// ---- sink: session set from query ----
function queryController(req, session) {
  // ruleid: vygl.javascript.trustbound.nestjs-session-taint
  session.orgId = req.query.orgId;
}

// ---- ok: `.body` read on a non-request object (not the handler param) — anchored source binds $REQ to req only ----
function importController(req, session) {
  const snapshot = loadSnapshot();
  // ok: vygl.javascript.trustbound.nestjs-session-taint
  session.imported = snapshot.body.value;
}

// ---- ok: session value from DB-sourced principal ----
async function safeController(req, session) {
  const user = await userService.findById(AUTHENTICATED_ID);
  // ok: vygl.javascript.trustbound.nestjs-session-taint
  session.userId = user.id;
}

// ---- ok: JWT sign from DB-sourced user record ----
async function safeJwt(req) {
  const user = await userService.findVerifiedUser(TRUSTED_ID);
  // ok: vygl.javascript.trustbound.nestjs-session-taint
  return jwt.sign({ sub: user.id, role: user.role }, SECRET, { expiresIn: "1h" });
}

// Arity alone does not make a callback an HTTP handler: the first parameter of
// this collection callback merely has request-shaped property names.
function vyglNotARequestHandler(records) {
  records.forEach(async (record, index) => {
    // ok: vygl.javascript.trustbound.nestjs-session-taint
    session.userId = record.body.userId;
  });
}

// An assignment to an arbitrary object property is not a session write, and
// `.set()` / `.sign()` on unrelated receivers are not session or JWT sinks.
function profileController(req, res, cache, signer) {
  const user = {};
  // ok: vygl.javascript.trustbound.nestjs-session-taint
  user.displayName = req.body.displayName;
  // ok: vygl.javascript.trustbound.nestjs-session-taint
  cache.set("last-search", req.query.q);
  // ok: vygl.javascript.trustbound.nestjs-session-taint
  const sig = signer.sign(req.body.document);
  res.json({ user, sig });
}

// Sign options become claims (subject -> sub, expiresIn -> exp): request data
// there crosses the same trust boundary as request data in the payload.
function tokenController(req, res) {
  // ruleid: vygl.javascript.trustbound.nestjs-session-taint
  return jwt.sign({ scope: "user" }, SECRET, { subject: req.body.sub, expiresIn: req.query.ttl });
}
function jwtServiceOptionsController(req, jwtService) {
  // ruleid: vygl.javascript.trustbound.nestjs-session-taint
  return jwtService.sign({ scope: "user" }, { subject: req.body.sub });
}
// request data that only reaches the completion callback's closure is not a claim
function tokenCallbackController(req, res) {
  // ok: vygl.javascript.trustbound.nestjs-session-taint
  jwt.sign({ sub: CURRENT_USER_ID }, SECRET, { expiresIn: "1h" }, (err, t) => res.json({ t, echo: req.query.echo }));
}

// A local alias of the session object is still the session.
function aliasController(req, res) {
  const s = req.session;
  // ruleid: vygl.javascript.trustbound.nestjs-session-taint
  s.role = req.body.role;
  const draft = {};
  // ok: vygl.javascript.trustbound.nestjs-session-taint
  draft.role = req.body.role;
  res.json(draft);
}

// Session reached through the request object: reported once, by
// vygl.javascript.trustbound.express-session-taint (ownership), not here.
function loginController(req, res) {
  // ok: vygl.javascript.trustbound.nestjs-session-taint
  req.session.role = req.body.role;
}

// The injected session object under another conventional name is still a sink.
function switchOrg(req, userSession) {
  // ruleid: vygl.javascript.trustbound.nestjs-session-taint
  userSession.orgId = req.body.orgId;
}

// --- precision audit (ownership) ---
// `request.session.set(...)` is the @fastify/secure-session API and is reported
// by vygl.javascript.trustbound.fastify-session-taint, not a second time here.
function vyglOwnershipProbe(request, reply) {
  // ok: vygl.javascript.trustbound.nestjs-session-taint
  request.session.set("userId", request.body.userId);
}

// AWS-Lambda-style handler: the request arrives as `event`, next to `context`.
exports.vyglLambdaHandler = async (event, context) => {
  // ruleid: vygl.javascript.trustbound.nestjs-session-taint
  return jwt.sign({ sub: event.body.userId, role: event.body.role }, SECRET);
};

// A collection callback over records that are merely called `event` is not a handler.
function vyglNotALambdaHandler(calendarEvents) {
  calendarEvents.forEach(async (event, index) => {
  // ok: vygl.javascript.trustbound.nestjs-session-taint
  return jwt.sign({ sub: event.body.userId, role: event.body.role }, SECRET);
  });
}
