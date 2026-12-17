const express = require("express");
const app = express();
app.use(express.json());

const Users = db.collection("users");

app.post("/login", (req, res) => {
  // ruleid: vygl.javascript.express.nosql-injection
  Users.findOne({ user: req.body.user, pass: req.body.pass }, (e, u) => {
    res.json(u);
  });
});

app.get("/search", (req, res) => {
  // ruleid: vygl.javascript.express.nosql-injection
  Users.find(req.query).toArray((e, rows) => res.json(rows));
});

app.post("/safe", (req, res) => {
  // ok: vygl.javascript.express.nosql-injection
  Users.findOne({ user: String(req.body.user) }, (e, u) => res.json(u));
});

// Strapi-style service method (NOT an Express handler): request data never
// flows here, so the rule must not fire.
const resetPasswordByEmail = async (email, attributes) => {
  // ok: vygl.javascript.express.nosql-injection
  const user = await strapi.db.query("admin::user").findOne({ where: { email } });
  // ok: vygl.javascript.express.nosql-injection
  return strapi.db.query("admin::user").update({ where: { id: user.id }, data: attributes });
};
