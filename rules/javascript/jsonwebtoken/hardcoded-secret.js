const jwt = require("jsonwebtoken");

function signToken(payload) {
  // ruleid: vygl.javascript.jsonwebtoken.hardcoded-secret
  return jwt.sign(payload, "super-secret-key", { expiresIn: "1h" });
}

function signToken2(payload) {
  // ruleid: vygl.javascript.jsonwebtoken.hardcoded-secret
  return jwt.sign(payload, "myJwtPassword123");
}

function verifyToken(token) {
  // ruleid: vygl.javascript.jsonwebtoken.hardcoded-secret
  return jwt.verify(token, "super-secret-key", { algorithms: ["HS256"] });
}

function signSafe(payload) {
  // ok: vygl.javascript.jsonwebtoken.hardcoded-secret
  return jwt.sign(payload, process.env.JWT_SECRET, { expiresIn: "1h" });
}

function verifySafe(token) {
  // ok: vygl.javascript.jsonwebtoken.hardcoded-secret
  return jwt.verify(token, process.env.JWT_SECRET, { algorithms: ["HS256"] });
}

// --- precision audit (recall): env-with-literal-fallback and jose keys ---
function signFallback(payload) {
  // ruleid: vygl.javascript.jsonwebtoken.hardcoded-secret
  return jwt.sign(payload, process.env.JWT_SECRET || "dev-secret-change-me", { expiresIn: "1h" });
}

function verifyFallback(token) {
  // ruleid: vygl.javascript.jsonwebtoken.hardcoded-secret
  return jwt.verify(token, process.env.JWT_SECRET ?? "dev-secret-change-me");
}

function signEmptyFallback(payload) {
  // an empty fallback is reported by empty-or-falsy-secret, not as a hardcoded secret
  // ok: vygl.javascript.jsonwebtoken.hardcoded-secret
  return jwt.sign(payload, process.env.JWT_SECRET || "", { expiresIn: "1h" });
}

const { SignJWT, jwtVerify } = require("jose");

// ruleid: vygl.javascript.jsonwebtoken.hardcoded-secret
const SESSION_SECRET = new TextEncoder().encode(process.env.JWT_SECRET || "default-secret-change-me");

// ruleid: vygl.javascript.jsonwebtoken.hardcoded-secret
const signingKey = new TextEncoder().encode("static-signing-key");

// ok: vygl.javascript.jsonwebtoken.hardcoded-secret
const envOnlySecret = new TextEncoder().encode(process.env.JWT_SECRET);

function encodeGreeting(userInput) {
  // encoding a fixed message or user input is not key material
  // ok: vygl.javascript.jsonwebtoken.hardcoded-secret
  const hello = new TextEncoder().encode("hello world");
  // ok: vygl.javascript.jsonwebtoken.hardcoded-secret
  const bytes = new TextEncoder().encode(userInput);
  return [hello, bytes];
}
