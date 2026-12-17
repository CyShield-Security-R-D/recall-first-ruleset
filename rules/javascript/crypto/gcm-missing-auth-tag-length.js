const crypto = require('crypto');
const nodeCrypto = require('node:crypto');
const { createDecipheriv } = require('crypto');

function unwrapSessionBlob(blob, sessionKey) {
  const nonce = blob.subarray(0, 12);
  const tag = blob.subarray(blob.length - 16);
  // ruleid: vygl.javascript.crypto.gcm-missing-auth-tag-length
  const opener = crypto.createDecipheriv('aes-256-gcm', sessionKey, nonce);
  opener.setAuthTag(tag);
  return Buffer.concat([opener.update(blob.subarray(12, blob.length - 16)), opener.final()]);
}

function unwrapBackup(sealed, backupKey, nonce) {
  // ruleid: vygl.javascript.crypto.gcm-missing-auth-tag-length
  const first = nodeCrypto.createDecipheriv('AES-128-GCM', backupKey, nonce);
  // ruleid: vygl.javascript.crypto.gcm-missing-auth-tag-length
  const second = createDecipheriv('aes-192-gcm', backupKey, nonce);
  return [first, second];
}

function unwrapWithPinnedTag(sealed, backupKey, nonce, tag) {
  if (tag.length !== 16) throw new Error('unexpected tag size');
  // ok: vygl.javascript.crypto.gcm-missing-auth-tag-length
  const opener = crypto.createDecipheriv('aes-256-gcm', backupKey, nonce, { authTagLength: 16 });
  opener.setAuthTag(tag);
  return opener;
}

function unwrapOtherModes(backupKey, nonce) {
  // ok: vygl.javascript.crypto.gcm-missing-auth-tag-length
  const cbc = crypto.createDecipheriv('aes-256-cbc', backupKey, nonce);
  // ok: vygl.javascript.crypto.gcm-missing-auth-tag-length
  const chacha = nodeCrypto.createDecipheriv('chacha20-poly1305', backupKey, nonce);
  // ok: vygl.javascript.crypto.gcm-missing-auth-tag-length
  const sealer = crypto.createCipheriv('aes-256-gcm', backupKey, nonce);
  return [cbc, chacha, sealer];
}
