const jwt = require("jsonwebtoken");

function sign1(payload, secret) {
  // ruleid: vygl.javascript.jsonwebtoken.sign-algorithm-none
  return jwt.sign(payload, secret, { algorithm: "none" });
}

function sign2(payload) {
  // ruleid: vygl.javascript.jsonwebtoken.sign-algorithm-none
  return jwt.sign(payload, null, { algorithm: 'none', expiresIn: "1h" });
}

function signSafe(payload, secret) {
  // ok: vygl.javascript.jsonwebtoken.sign-algorithm-none
  return jwt.sign(payload, secret, { algorithm: "HS256", expiresIn: "1h" });
}
