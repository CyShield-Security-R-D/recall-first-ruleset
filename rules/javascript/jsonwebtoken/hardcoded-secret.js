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
