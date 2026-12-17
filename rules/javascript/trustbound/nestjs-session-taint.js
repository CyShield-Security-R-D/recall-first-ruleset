// NestJS trust boundary violation patterns (JavaScript mode)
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
