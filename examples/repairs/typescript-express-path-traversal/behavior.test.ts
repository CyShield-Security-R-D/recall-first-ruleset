// Behaviour to preserve: files in the base (and below) are served; unknown names 404.
// Must PASS on both vulnerable.ts and the repair.
import assert from "node:assert/strict";
import { test } from "node:test";
import { makeHandler } from "./app.ts";
import { fakeRes, tree } from "./fakes.ts";

function get(file: string) {
  const { base } = tree();
  const res = fakeRes();
  makeHandler(base)({ query: { file } }, res);
  return res.out;
}

test("top-level file", () => assert.deepEqual(get("readme.txt"), { status: 200, body: "public readme" }));
test("nested file", () => assert.deepEqual(get("guides/setup.txt"), { status: 200, body: "setup guide" }));
test("missing file", () => assert.equal(get("nope.txt").status, 404));
