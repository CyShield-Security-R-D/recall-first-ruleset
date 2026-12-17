const jwt = require("jsonwebtoken");

function authenticate(req) {
  const token = req.headers.authorization.split(" ")[1];
  // ruleid: vygl.javascript.jsonwebtoken.decode-used-for-authz
  const payload = jwt.decode(token);
  return payload.userId;
}

function isAdmin(token) {
  // ruleid: vygl.javascript.jsonwebtoken.decode-used-for-authz
  const claims = jwt.decode(token, { complete: true });
  return claims.payload.role === "admin";
}

function safeVerify(token, secret) {
  // ok: vygl.javascript.jsonwebtoken.decode-used-for-authz
  const payload = jwt.verify(token, secret, { algorithms: ["HS256"] });
  return payload.userId;
}
