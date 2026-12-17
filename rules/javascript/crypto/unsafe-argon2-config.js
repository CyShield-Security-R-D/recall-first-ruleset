const argon2 = require('argon2');
const hasher = require('argon2');

async function storeCredential(account, plaintext) {
  // ruleid: vygl.javascript.crypto.unsafe-argon2-config
  account.digest = await argon2.hash(plaintext, { type: argon2.argon2i, memoryCost: 4096 });
  return account.save();
}

// ruleid: vygl.javascript.crypto.unsafe-argon2-config
const legacyProfile = {
  timeCost: 2,
  type: hasher.argon2d,
  parallelism: 1,
};

async function storeLegacy(plaintext) {
  return hasher.hash(plaintext, legacyProfile);
}

// ok: vygl.javascript.crypto.unsafe-argon2-config
const recommendedProfile = {
  type: argon2.argon2id,
  memoryCost: 19456,
  timeCost: 2,
};

async function storeRecommended(account, plaintext) {
  // ok: vygl.javascript.crypto.unsafe-argon2-config
  account.digest = await hasher.hash(plaintext, { type: hasher.argon2id, timeCost: 3 });
  // ok: vygl.javascript.crypto.unsafe-argon2-config
  account.fallback = await argon2.hash(plaintext, { memoryCost: 65536 });
  return account.save();
}
