const crypto = require('crypto');
const { createDecipheriv } = require('crypto');

function openEnvelopeUnchecked(masterKey, nonce, sealedBody, tag) {
  const opener = crypto.createDecipheriv('aes-256-gcm', masterKey, nonce);
  opener.setAuthTag(tag);
  // ruleid: vygl.javascript.node-stdlib.aead-missing-final
  return opener.update(sealedBody).toString('utf8');
}

function openChunkUnchecked(masterKey, nonce, chunk, tag) {
  const stream = createDecipheriv('chacha20-poly1305', masterKey, nonce, { authTagLength: 16 });
  stream.setAuthTag(tag);
  // ruleid: vygl.javascript.node-stdlib.aead-missing-final
  const clear = stream.update(chunk, null, 'utf8');
  return clear;
}

function openEnvelope(masterKey, nonce, sealedBody, tag) {
  const opener = crypto.createDecipheriv('aes-256-gcm', masterKey, nonce);
  opener.setAuthTag(tag);
  // ok: vygl.javascript.node-stdlib.aead-missing-final
  return Buffer.concat([opener.update(sealedBody), opener.final()]).toString('utf8');
}

function openChunk(masterKey, nonce, chunk, tag) {
  const stream = createDecipheriv('aes-128-ccm', masterKey, nonce, { authTagLength: 16 });
  stream.setAuthTag(tag);
  // ok: vygl.javascript.node-stdlib.aead-missing-final
  let clear = stream.update(chunk, 'base64', 'utf8');
  stream.final();
  return clear;
}

function openLegacyRecord(recordKey, iv, record) {
  const cbc = crypto.createDecipheriv('aes-256-cbc', recordKey, iv);
  // ok: vygl.javascript.node-stdlib.aead-missing-final
  return cbc.update(record, 'hex', 'utf8');
}
