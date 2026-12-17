const jwt = require("jsonwebtoken");

function verify1(token, publicKey) {
  // ruleid: vygl.javascript.jsonwebtoken.verify-missing-audience
  return jwt.verify(token, publicKey, { algorithms: ["RS256"] });
}

function verify2(token, secret) {
  // ruleid: vygl.javascript.jsonwebtoken.verify-missing-audience
  return jwt.verify(token, secret, { algorithms: ["HS256"], issuer: "auth.example.com" });
}

function verifySafe(token, publicKey) {
  // ok: vygl.javascript.jsonwebtoken.verify-missing-audience
  return jwt.verify(token, publicKey, { algorithms: ["RS256"], audience: "my-api" });
}
