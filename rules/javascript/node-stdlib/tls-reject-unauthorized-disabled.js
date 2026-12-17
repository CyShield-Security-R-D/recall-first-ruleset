const https = require("https");
const fs = require("fs");

function fetchInsecure(url, cb) {
  // ruleid: vygl.javascript.node-stdlib.tls-reject-unauthorized-disabled
  const options = { rejectUnauthorized: false };
  https.get(url, options, cb);
}

function disableGlobally() {
  // ruleid: vygl.javascript.node-stdlib.tls-reject-unauthorized-disabled
  process.env.NODE_TLS_REJECT_UNAUTHORIZED = "0";
}

function mutateAgent(agent) {
  // ruleid: vygl.javascript.node-stdlib.tls-reject-unauthorized-disabled
  agent.rejectUnauthorized = false;
}

function fetchSecure(url, cb) {
  // ok: vygl.javascript.node-stdlib.tls-reject-unauthorized-disabled
  const options = { rejectUnauthorized: true, ca: fs.readFileSync("ca.pem") };
  https.get(url, options, cb);
}

module.exports = { fetchInsecure, disableGlobally, mutateAgent, fetchSecure };
