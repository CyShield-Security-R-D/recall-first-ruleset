const jwt = require("jsonwebtoken");

function issue1(user, secret) {
  // ruleid: vygl.javascript.jsonwebtoken.sign-missing-expiration
  return jwt.sign({ sub: user.id, role: user.role }, secret);
}

function issue2(user, secret) {
  // ruleid: vygl.javascript.jsonwebtoken.sign-missing-expiration
  return jwt.sign({ sub: user.id }, secret, { algorithm: "HS256" });
}

function issueSafe(user, secret) {
  // ok: vygl.javascript.jsonwebtoken.sign-missing-expiration
  return jwt.sign({ sub: user.id }, secret, { expiresIn: "15m" });
}

function issueSafeExpClaim(user, secret) {
  // ok: vygl.javascript.jsonwebtoken.sign-missing-expiration
  return jwt.sign({ sub: user.id, exp: Math.floor(Date.now() / 1000) + 900 }, secret);
}
