const jwt = require("jsonwebtoken");

function check1(token, secret) {
  // ruleid: vygl.javascript.jsonwebtoken.verify-algorithms-not-pinned
  return jwt.verify(token, secret);
}

function check2(token, secret) {
  // ruleid: vygl.javascript.jsonwebtoken.verify-algorithms-not-pinned
  jwt.verify(token, secret, function (err, decoded) {
    if (err) throw err;
    return decoded;
  });
}

function check3(token, publicKey) {
  // ruleid: vygl.javascript.jsonwebtoken.verify-algorithms-not-pinned
  return jwt.verify(token, publicKey, { audience: "api" });
}

function safe1(token, secret) {
  // ok: vygl.javascript.jsonwebtoken.verify-algorithms-not-pinned
  return jwt.verify(token, secret, { algorithms: ["HS256"] });
}

function safe2(token, publicKey) {
  // ok: vygl.javascript.jsonwebtoken.verify-algorithms-not-pinned
  return jwt.verify(token, publicKey, { algorithms: ["RS256"], audience: "api" });
}
