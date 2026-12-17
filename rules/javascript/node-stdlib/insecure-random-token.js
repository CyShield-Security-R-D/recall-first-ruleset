const crypto = require("crypto");

function createSession() {
  // ruleid: vygl.javascript.node-stdlib.insecure-random-token
  const sessionToken = Math.random().toString(36).slice(2);
  return sessionToken;
}

function resetSecret() {
  // ruleid: vygl.javascript.node-stdlib.insecure-random-token
  const resetSecret = "reset-" + Math.random();
  return resetSecret;
}

function makeOtp() {
  // ruleid: vygl.javascript.node-stdlib.insecure-random-token
  const otpCode = Math.floor(Math.random() * 1000000);
  return otpCode;
}

function secureToken() {
  // ok: vygl.javascript.node-stdlib.insecure-random-token
  const sessionToken = crypto.randomBytes(32).toString("hex");
  return sessionToken;
}

function pickRandomColor(colors) {
  // ok: vygl.javascript.node-stdlib.insecure-random-token
  const index = Math.floor(Math.random() * colors.length);
  return colors[index];
}

module.exports = { createSession, resetSecret, makeOtp, secureToken, pickRandomColor };
