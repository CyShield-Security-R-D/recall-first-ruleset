const crypto = require('crypto');
const nodeCrypto = require('node:crypto');
const { createCipher, createDecipher, createCipheriv } = require('crypto');

function sealNote(noteText, passphrase) {
  // ruleid: vygl.javascript.crypto.create-cipher-no-iv
  const enc = crypto.createCipher('aes-192-cbc', passphrase);
  return enc.update(noteText, 'utf8', 'base64') + enc.final('base64');
}

function openNote(blob, passphrase) {
  // ruleid: vygl.javascript.crypto.create-cipher-no-iv
  const dec = nodeCrypto.createDecipher('aes-192-cbc', passphrase);
  return dec.update(blob, 'base64', 'utf8') + dec.final('utf8');
}

function legacyPair(passphrase) {
  // ruleid: vygl.javascript.crypto.create-cipher-no-iv
  const a = createCipher('aes-128-ctr', passphrase);
  // ruleid: vygl.javascript.crypto.create-cipher-no-iv
  const b = createDecipher('aes-128-ctr', passphrase);
  return [a, b];
}

function sealNoteProperly(noteText, rawKey) {
  const nonce = crypto.randomBytes(16);
  // ok: vygl.javascript.crypto.create-cipher-no-iv
  const enc = crypto.createCipheriv('aes-256-cbc', rawKey, nonce);
  const body = Buffer.concat([enc.update(noteText, 'utf8'), enc.final()]);
  return Buffer.concat([nonce, body]);
}

function openNoteProperly(packed, rawKey) {
  const nonce = packed.subarray(0, 16);
  // ok: vygl.javascript.crypto.create-cipher-no-iv
  const dec = nodeCrypto.createDecipheriv('aes-256-cbc', rawKey, nonce);
  // ok: vygl.javascript.crypto.create-cipher-no-iv
  const spare = createCipheriv('aes-256-ctr', rawKey, nonce);
  return Buffer.concat([dec.update(packed.subarray(16)), dec.final()]);
}
