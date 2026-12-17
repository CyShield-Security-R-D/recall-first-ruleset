const crypto = require("crypto");

function fingerprint(data) {
  // ruleid: vygl.javascript.node-stdlib.weak-hash-algorithm
  return crypto.createHash("md5").update(data).digest("hex");
}

function legacyChecksum(data) {
  // ruleid: vygl.javascript.node-stdlib.weak-hash-algorithm
  return crypto.createHash("sha1").update(data).digest("hex");
}

function signMessage(key, msg) {
  // ruleid: vygl.javascript.node-stdlib.weak-hash-algorithm
  return crypto.createHmac("sha1", key).update(msg).digest("hex");
}

function secureDigest(data) {
  // ok: vygl.javascript.node-stdlib.weak-hash-algorithm
  return crypto.createHash("sha256").update(data).digest("hex");
}

function secureMac(key, msg) {
  // ok: vygl.javascript.node-stdlib.weak-hash-algorithm
  return crypto.createHmac("sha512", key).update(msg).digest("hex");
}

module.exports = { fingerprint, legacyChecksum, signMessage, secureDigest, secureMac };
