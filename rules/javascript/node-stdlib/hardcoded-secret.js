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
