const express = require("express");
const app = express();
let collection;

// $where built from an interpolated template literal (NodeGoat allocations shape)
app.get("/a", (req, res) => {
  const threshold = req.query.threshold;
  // ruleid: vygl.javascript.express.nosql-where-injection
  const criteria = { $where: `this.userId == 1 && this.stocks > '${threshold}'` };
  collection.find(criteria).toArray(() => res.end());
});

// $where built from string concatenation
app.get("/b", (req, res) => {
  const t = req.query.t;
  // ruleid: vygl.javascript.express.nosql-where-injection
  collection.find({ $where: "this.qty > " + t }).toArray(() => res.end());
});

// safe — typed scalar comparison with a standard operator, no $where
app.get("/c", (req, res) => {
  const qty = Number(req.query.qty);
  // ok: vygl.javascript.express.nosql-where-injection
  collection.find({ qty: { $gt: qty } }).toArray(() => res.end());
});

// safe — constant $where with no interpolation or input
function fixedRule() {
  // ok: vygl.javascript.express.nosql-where-injection
  return collection.find({ $where: "this.active == true" });
}
