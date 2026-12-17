// Repair example for vygl.javascript.express.ssrf-request -- VULNERABLE version.
// A link-preview handler that fetches any URL the client supplies.
async function preview(req, res) {
  const r = await fetch(req.query.url);
  res.json({ status: r.status, title: (await r.text()).slice(0, 80) });
}

module.exports = { preview };
