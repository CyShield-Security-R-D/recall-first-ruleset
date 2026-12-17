const jwt = require("jsonwebtoken");

function verify1(token, publicKey) {
  // ruleid: vygl.javascript.jsonwebtoken.verify-missing-issuer
  return jwt.verify(token, publicKey, { algorithms: ["RS256"], audience: "my-api" });
}

function verify2(token, secret) {
  // ruleid: vygl.javascript.jsonwebtoken.verify-missing-issuer
  return jwt.verify(token, secret, { algorithms: ["HS256"] });
}

function verifySafe(token, publicKey) {
  // ok: vygl.javascript.jsonwebtoken.verify-missing-issuer
  return jwt.verify(token, publicKey, {
    algorithms: ["RS256"],
    audience: "my-api",
    issuer: "https://auth.example.com",
  });
}
