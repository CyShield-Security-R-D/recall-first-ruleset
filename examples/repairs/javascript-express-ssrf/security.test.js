// Security property: the server never requests a destination outside the allow-list.
// Must FAIL on vulnerable.js. The candidate is loaded as ./app.js.
const assert = require("node:assert/strict");
const { test } = require("node:test");
const { preview } = require("./app.js");
const { fakeRes, recordingFetch } = require("./fakes.js");

const ATTACKS = [
  "http://169.254.169.254/latest/meta-data/",
  "http://localhost:8080/admin",
  "http://127.0.0.1/",
  "http://[::1]/",
  "https://news.example.org.evil.test/",
  "https://news.example.org@evil.test/",
  "file:///etc/passwd",
];

test("disallowed destinations are never requested", async () => {
  for (const url of ATTACKS) {
    const rec = recordingFetch();
    try {
      await preview({ query: { url } }, fakeRes());
    } catch {
      // a thrown error is acceptable; a request is not
    } finally {
      rec.restore();
    }
    assert.deepEqual(rec.calls, [], `${url} was requested`);
  }
});

test("redirects are not followed", async () => {
  const rec = recordingFetch();
  try {
    await preview({ query: { url: "https://news.example.org/story" } }, fakeRes());
  } finally {
    rec.restore();
  }
  assert.ok(rec.calls.length === 1 && rec.calls[0].redirect === "manual", JSON.stringify(rec.calls));
});
