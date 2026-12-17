const jwt = require("jsonwebtoken");

function sign1(payload) {
  // ruleid: vygl.javascript.jsonwebtoken.weak-secret-literal
  return jwt.sign(payload, "secret", { expiresIn: "1h" });
}

function sign2(payload) {
  // ruleid: vygl.javascript.jsonwebtoken.weak-secret-literal
  return jwt.sign(payload, "pass123", { expiresIn: "1h" });
}

function verify1(token) {
  // ruleid: vygl.javascript.jsonwebtoken.weak-secret-literal
  return jwt.verify(token, "changeme", { algorithms: ["HS256"] });
}

function signStrong(payload) {
  // ok: vygl.javascript.jsonwebtoken.weak-secret-literal
  return jwt.sign(payload, process.env.JWT_SECRET, { expiresIn: "1h" });
}
