const jwt = require("jsonwebtoken");

function verify1(token, publicKey) {
  // ruleid: vygl.javascript.jsonwebtoken.alg-confusion-symmetric-with-public-key
  return jwt.verify(token, publicKey, { algorithms: ["HS256"] });
}

function verify2(token, rsaPubKey) {
  // ruleid: vygl.javascript.jsonwebtoken.alg-confusion-symmetric-with-public-key
  return jwt.verify(token, rsaPubKey, { algorithms: ["HS256", "RS256"] });
}

function verify3(token, signingCert) {
  // ruleid: vygl.javascript.jsonwebtoken.alg-confusion-symmetric-with-public-key
  return jwt.verify(token, signingCert, { algorithms: ["HS512"] });
}

function verifySafe(token, publicKey) {
  // ok: vygl.javascript.jsonwebtoken.alg-confusion-symmetric-with-public-key
  return jwt.verify(token, publicKey, { algorithms: ["RS256"] });
}

function verifySafeHmac(token, secret) {
  // ok: vygl.javascript.jsonwebtoken.alg-confusion-symmetric-with-public-key
  return jwt.verify(token, secret, { algorithms: ["HS256"] });
}
