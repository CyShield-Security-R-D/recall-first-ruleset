import * as jose from 'jose';
import { readFileSync } from 'node:fs';

const { JWK, JWT } = jose;

function readClaimsLoosely(bearer) {
  // ruleid: vygl.javascript.jsonwebtoken.jose-jwk-none-key
  return JWT.verify(bearer, JWK.None);
}

function readClaimsWithOptions(bearer) {
  // ruleid: vygl.javascript.jsonwebtoken.jose-jwk-none-key
  return jose.JWT.verify(bearer, jose.JWK.None, { issuer: 'https://id.example.net' });
}

function pickKey(isDevelopment, realKey) {
  // ruleid: vygl.javascript.jsonwebtoken.jose-jwk-none-key
  return isDevelopment ? JWK.None : realKey;
}

function readClaims(bearer) {
  const verifyKey = JWK.asKey(readFileSync('/etc/idp/signing.pub'));
  // ok: vygl.javascript.jsonwebtoken.jose-jwk-none-key
  return JWT.verify(bearer, verifyKey, { algorithms: ['ES256'] });
}

function readClaimsSymmetric(bearer, sharedSecret) {
  // ok: vygl.javascript.jsonwebtoken.jose-jwk-none-key
  const key = jose.JWK.asKey({ kty: 'oct', k: sharedSecret });
  // ok: vygl.javascript.jsonwebtoken.jose-jwk-none-key
  return jose.JWT.verify(bearer, key, { algorithms: ['HS256'] });
}
