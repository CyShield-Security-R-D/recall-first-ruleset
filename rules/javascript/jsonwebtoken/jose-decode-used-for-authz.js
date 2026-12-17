const { decodeJwt, decodeProtectedHeader, jwtVerify } = require("jose");

function authenticate(token) {
  // ruleid: vygl.javascript.jsonwebtoken.jose-decode-used-for-authz
  const claims = decodeJwt(token);
  return claims.sub;
}

function pickKey(token) {
  // ruleid: vygl.javascript.jsonwebtoken.jose-decode-used-for-authz
  const header = decodeProtectedHeader(token);
  return header.kid;
}

async function safe(token, key) {
  // ok: vygl.javascript.jsonwebtoken.jose-decode-used-for-authz
  const { payload } = await jwtVerify(token, key, { algorithms: ["RS256"] });
  return payload.sub;
}
