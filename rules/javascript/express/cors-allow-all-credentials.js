const express = require("express");
const cors = require("cors");
const app = express();

// ruleid: vygl.javascript.express.cors-allow-all-credentials
app.use(cors({ origin: "*", credentials: true }));

// ruleid: vygl.javascript.express.cors-allow-all-credentials
const mw = cors({ origin: true, credentials: true });

// ok: vygl.javascript.express.cors-allow-all-credentials
app.use(cors({ origin: "https://app.example.com", credentials: true }));

// Mitigation named by the rule message: explicit allowlist of trusted domains
// while credentials remain enabled.
const allowedOrigins = ["https://app.example.com", "https://admin.example.com"];

// ok: vygl.javascript.express.cors-allow-all-credentials
app.use(cors({ origin: allowedOrigins, credentials: true }));

// ok: vygl.javascript.express.cors-allow-all-credentials
app.use(
  cors({
    origin: (origin, cb) => cb(null, allowedOrigins.includes(origin)),
    credentials: true,
  })
);
