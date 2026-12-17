const crypto = require("crypto");

function encryptLegacy(key, iv, data) {
  // ruleid: vygl.javascript.node-stdlib.insecure-cipher-algorithm
  const cipher = crypto.createCipheriv("des-ede3-cbc", key, iv);
  return Buffer.concat([cipher.update(data), cipher.final()]);
}

function encryptEcb(key, data) {
  // ruleid: vygl.javascript.node-stdlib.insecure-cipher-algorithm
  const cipher = crypto.createCipheriv("aes-256-ecb", key, null);
  return Buffer.concat([cipher.update(data), cipher.final()]);
}

function decryptRc4(key, iv, data) {
  // ruleid: vygl.javascript.node-stdlib.insecure-cipher-algorithm
  const decipher = crypto.createDecipheriv("rc4", key, iv);
  return Buffer.concat([decipher.update(data), decipher.final()]);
}

function encryptStrong(key, iv, data) {
  // ok: vygl.javascript.node-stdlib.insecure-cipher-algorithm
  const cipher = crypto.createCipheriv("aes-256-gcm", key, iv);
  return Buffer.concat([cipher.update(data), cipher.final()]);
}

module.exports = { encryptLegacy, encryptEcb, decryptRc4, encryptStrong };
