const express = require("express");
const app = express();

app.get("/login", (req, res) => {
  // ruleid: vygl.javascript.express.cookie-missing-secure
  res.cookie("session", "abc123", { httpOnly: true });
  res.end();
});

app.get("/set", (req, res) => {
  // ruleid: vygl.javascript.express.cookie-missing-secure
  res.cookie("token", "xyz");
  res.end();
});

app.get("/safe", (req, res) => {
  // ok: vygl.javascript.express.cookie-missing-secure
  res.cookie("session", "abc123", { httpOnly: true, secure: true, sameSite: "strict" });
  res.end();
});
