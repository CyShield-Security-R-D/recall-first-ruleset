const jwt = require("jsonwebtoken");

const SECRET = process.env.JWT_SECRET;

function issueUnsafe(user) {
  // ruleid: vygl.javascript.node-stdlib.jwt-none-algorithm
  return jwt.sign({ sub: user.id }, SECRET, { algorithm: "none" });
}

function verifyUnsafe(token) {
  // ruleid: vygl.javascript.node-stdlib.jwt-none-algorithm
  return jwt.verify(token, SECRET, { algorithms: ["none"] });
}

function verifyMixedUnsafe(token) {
  // ruleid: vygl.javascript.node-stdlib.jwt-none-algorithm
  return jwt.verify(token, SECRET, { algorithms: ["HS256", "none"] });
}

function issueSafe(user) {
  // ok: vygl.javascript.node-stdlib.jwt-none-algorithm
  return jwt.sign({ sub: user.id }, SECRET, { algorithm: "HS256" });
}

function verifySafe(token) {
  // ok: vygl.javascript.node-stdlib.jwt-none-algorithm
  return jwt.verify(token, SECRET, { algorithms: ["HS256"] });
}

module.exports = { issueUnsafe, verifyUnsafe, verifyMixedUnsafe, issueSafe, verifySafe };
