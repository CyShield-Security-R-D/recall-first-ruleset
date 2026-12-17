const jwt = require("jsonwebtoken");

function verify1(token, secret) {
  // ruleid: vygl.javascript.jsonwebtoken.ignore-expiration
  return jwt.verify(token, secret, { algorithms: ["HS256"], ignoreExpiration: true });
}

function verify2(token, secret) {
  // ruleid: vygl.javascript.jsonwebtoken.ignore-expiration
  return jwt.verify(token, secret, { ignoreExpiration: true });
}

function verifySafe(token, secret) {
  // ok: vygl.javascript.jsonwebtoken.ignore-expiration
  return jwt.verify(token, secret, { algorithms: ["HS256"], maxAge: "2h" });
}
