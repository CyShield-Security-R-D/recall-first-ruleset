const jwt = require("jsonwebtoken");

function check1(token, secret) {
  // ruleid: vygl.javascript.jsonwebtoken.verify-algorithms-none
  return jwt.verify(token, secret, { algorithms: ["none"] });
}

function check2(token, secret) {
  // ruleid: vygl.javascript.jsonwebtoken.verify-algorithms-none
  return jwt.verify(token, secret, { algorithms: ["none", "HS256"] });
}

function check3(token, secret) {
  // ruleid: vygl.javascript.jsonwebtoken.verify-algorithms-none
  return jwt.verify(token, secret, { algorithms: ['none'] });
}

function safe(token, secret) {
  // ok: vygl.javascript.jsonwebtoken.verify-algorithms-none
  return jwt.verify(token, secret, { algorithms: ["HS256"] });
}
