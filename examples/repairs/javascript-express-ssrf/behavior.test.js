// Behaviour to preserve: an allowed article is fetched and summarised as before.
// Must PASS on both vulnerable.js and the repair.
const assert = require("node:assert/strict");
const { test } = require("node:test");
const { preview } = require("./app.js");
const { fakeRes, recordingFetch } = require("./fakes.js");

test("allowed URL is fetched once and summarised", async () => {
  const rec = recordingFetch();
  const res = fakeRes();
  try {
    await preview({ query: { url: "https://news.example.org/story?id=7" } }, res);
  } finally {
    rec.restore();
  }
  assert.deepEqual(res.out.body, { status: 200, title: "<title>Example</title>" });
  assert.deepEqual(rec.calls.map((c) => c.url), ["https://news.example.org/story?id=7"]);
});
