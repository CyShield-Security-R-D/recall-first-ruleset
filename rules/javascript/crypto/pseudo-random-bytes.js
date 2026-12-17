const crypto = require('crypto');
const nodeCrypto = require('node:crypto');
// the destructured import itself resolves to crypto.pseudoRandomBytes
// ruleid: vygl.javascript.crypto.pseudo-random-bytes
const { pseudoRandomBytes, randomBytes } = require('crypto');

function newResetToken() {
  // ruleid: vygl.javascript.crypto.pseudo-random-bytes
  return crypto.pseudoRandomBytes(24).toString('hex');
}

function newSalt(done) {
  // ruleid: vygl.javascript.crypto.pseudo-random-bytes
  nodeCrypto.pseudoRandomBytes(16, (err, salt) => done(err, salt));
}

function newInviteCode() {
  // ruleid: vygl.javascript.crypto.pseudo-random-bytes
  const raw = pseudoRandomBytes(6);
  return raw.toString('base64url');
}

// ruleid: vygl.javascript.crypto.pseudo-random-bytes
const byteSource = crypto.pseudoRandomBytes;

function newResetTokenStrong() {
  // ok: vygl.javascript.crypto.pseudo-random-bytes
  return crypto.randomBytes(24).toString('hex');
}

function newInviteCodeStrong() {
  // ok: vygl.javascript.crypto.pseudo-random-bytes
  const raw = randomBytes(6);
  // ok: vygl.javascript.crypto.pseudo-random-bytes
  const filler = nodeCrypto.randomFillSync(Buffer.alloc(4));
  return raw.toString('base64url') + filler.toString('hex');
}
