// ruleid: vygl.javascript.node-stdlib.hardcoded-secret
const apiKey = "sk_live_8f3kd92jfh38dkfj39dk2";

// ruleid: vygl.javascript.node-stdlib.hardcoded-secret
const dbPassword = "Sup3rS3cretP@ss!";

const config = {
  host: "db.internal",
  // ruleid: vygl.javascript.node-stdlib.hardcoded-secret
  jwt_secret: "9a8b7c6d5e4f3a2b1c0d9e8f7a6b5c4d",
};

// ok: vygl.javascript.node-stdlib.hardcoded-secret
const apiKeyFromEnv = process.env.API_KEY;

// ok: vygl.javascript.node-stdlib.hardcoded-secret
const placeholderSecret = "your_secret_here";

// ok: vygl.javascript.node-stdlib.hardcoded-secret
const templatedSecret = `${process.env.SECRET}`;

module.exports = { apiKey, dbPassword, config, apiKeyFromEnv, placeholderSecret, templatedSecret };

// Display masks and redaction text are not credentials.
const demoCredentials = {
  // ok: vygl.javascript.node-stdlib.hardcoded-secret
  secret: "••••••••",
  // ok: vygl.javascript.node-stdlib.hardcoded-secret
  password: "************",
  // ok: vygl.javascript.node-stdlib.hardcoded-secret
  api_key: "[REDACTED-KEY]",
};

// Route and URL constants whose key merely ends in "Password".
const AuthEndpoints = {
  // ok: vygl.javascript.node-stdlib.hardcoded-secret
  ResetPassword: "/api/v1/auth/reset-password",
  // ok: vygl.javascript.node-stdlib.hardcoded-secret
  ForgotPassword: "https://auth.internal/forgot-password",
};

// Test doubles named as such.
// ok: vygl.javascript.node-stdlib.hardcoded-secret
const mockPassword = "mock-password";
// ok: vygl.javascript.node-stdlib.hardcoded-secret
const authToken = "test_token_here";

// Still reported: a URL that embeds credentials, and a provider test-mode key
// (the word "test" is inside the key, not a leading/trailing marker).
// ruleid: vygl.javascript.node-stdlib.hardcoded-secret
const dbSecret = "postgres://admin:hunter2hunter2@db.internal/app";
// ruleid: vygl.javascript.node-stdlib.hardcoded-secret
const stripeSecretKey = "sk_test_4eC39HqLyjWDarjtT1zdp7dc";

// A base64 secret may start with "/": it is not a route (digits and `+`/`=`
// inside the segments).
// ruleid: vygl.javascript.node-stdlib.hardcoded-secret
const signingSecret = "/Zk3mP9x+Qw7Lr2TtYb8Aa==";

// A test-double word in front of a random-looking value is a label, not a
// placeholder: the credential is still in the source.
const vyglLabelled = {
  // ruleid: vygl.javascript.node-stdlib.hardcoded-secret
  clientSecret: "test-9f8a7b6c5d4e3f2a1b0c9f8a",
  // ok: vygl.javascript.node-stdlib.hardcoded-secret
  adminPassword: "sample-password",
};
