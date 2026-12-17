const { jwtVerify } = require("jose");

async function check1(token, key) {
  // ruleid: vygl.javascript.jsonwebtoken.jose-verify-algorithms-none
  return await jwtVerify(token, key, { algorithms: ["none"] });
}

async function check2(token, key) {
  // ruleid: vygl.javascript.jsonwebtoken.jose-verify-algorithms-none
  return await jwtVerify(token, key, { algorithms: ['none', 'HS256'] });
}

async function safe(token, key) {
  // ok: vygl.javascript.jsonwebtoken.jose-verify-algorithms-none
  return await jwtVerify(token, key, { algorithms: ["RS256"] });
}
