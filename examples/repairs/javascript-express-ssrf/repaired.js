// Repair example for vygl.javascript.express.ssrf-request -- REPAIRED version.
// ssrf#allowlist-destination: parse with WHATWG URL, require https + an exact
// allow-listed host, request the re-serialised URL, and do not follow redirects.
const ALLOWED_HOSTS = new Set(["news.example.org", "blog.example.org"]);

function validated(raw) {
  let u;
  try {
    u = new URL(String(raw));
  } catch {
    return null;
  }
  if (u.protocol !== "https:" || !ALLOWED_HOSTS.has(u.hostname) || u.port !== "" ||
      u.username || u.password) {
    return null;
  }
  return u.toString();
}

async function preview(req, res) {
  const url = validated(req.query.url);
  if (!url) {
    return res.status(400).json({ error: "destination not allowed" });
  }
  const r = await fetch(url, { redirect: "manual" });
  res.json({ status: r.status, title: (await r.text()).slice(0, 80) });
}

module.exports = { preview };
