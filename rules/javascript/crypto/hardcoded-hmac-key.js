const crypto = require('crypto');
const nodeCrypto = require('node:crypto');

function signWebhook(payloadText) {
  // ruleid: vygl.javascript.crypto.hardcoded-hmac-key
  return crypto.createHmac('sha256', 'wh_sec_7f3a91c2d4').update(payloadText).digest('hex');
}

function signDownloadLink(pathname, expiresAt) {
  // ruleid: vygl.javascript.crypto.hardcoded-hmac-key
  const mac = nodeCrypto.createHmac('sha512', "download-link-signing-key");
  return mac.update(`${pathname}:${expiresAt}`).digest('base64url');
}

function signInvoice(invoiceId) {
  const invoiceSecret = 'inv-2f9c0b6e-static';
  // ruleid: vygl.javascript.crypto.hardcoded-hmac-key
  const mac = crypto.createHmac('sha256', invoiceSecret);
  return mac.update(String(invoiceId)).digest('hex');
}

function signWebhookFromEnv(payloadText) {
  // ok: vygl.javascript.crypto.hardcoded-hmac-key
  return crypto.createHmac('sha256', process.env.WEBHOOK_SECRET).update(payloadText).digest('hex');
}

async function signInvoiceFromVault(invoiceId, vault) {
  const invoiceKey = await vault.fetch('billing/invoice-hmac');
  // ok: vygl.javascript.crypto.hardcoded-hmac-key
  const mac = nodeCrypto.createHmac('sha256', invoiceKey);
  return mac.update(String(invoiceId)).digest('hex');
}

function fingerprint(text) {
  // ok: vygl.javascript.crypto.hardcoded-hmac-key
  return crypto.createHash('sha256').update('fixed-prefix').update(text).digest('hex');
}
