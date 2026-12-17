const jwt = require("jsonwebtoken");

function verify1(token) {
  // ruleid: vygl.javascript.jsonwebtoken.empty-or-falsy-secret
  return jwt.verify(token, "", { algorithms: ["HS256"] });
}

function verify2(token) {
  // ruleid: vygl.javascript.jsonwebtoken.empty-or-falsy-secret
  return jwt.verify(token, null);
}

function sign1(payload) {
  // ruleid: vygl.javascript.jsonwebtoken.empty-or-falsy-secret
  return jwt.sign(payload, "", { expiresIn: "1h" });
}

function verifySafe(token) {
  // ok: vygl.javascript.jsonwebtoken.empty-or-falsy-secret
  return jwt.verify(token, process.env.JWT_SECRET, { algorithms: ["HS256"] });
}
