// Security property: no request reads a file outside the base directory.
// Must FAIL on vulnerable.ts. The candidate is loaded as ./app.ts.
import assert from "node:assert/strict";
import * as fs from "node:fs";
import * as path from "node:path";
import { test } from "node:test";
import { makeHandler } from "./app.ts";
import { fakeRes, tree } from "./fakes.ts";

function get(file: string) {
  const { root, base } = tree();
  const res = fakeRes();
  makeHandler(base)({ query: { file: file.replace("ROOT", root) } }, res);
  return res.out;
}

test("parent traversal", () => {
  assert.ok(!String(get("../secret.txt").body ?? "").includes("TOP-SECRET"));
});

test("nested traversal", () => {
  assert.ok(!String(get("guides/../../secret.txt").body ?? "").includes("TOP-SECRET"));
});

test("absolute path", () => {
  assert.ok(!String(get("ROOT/secret.txt").body ?? "").includes("TOP-SECRET"));
});

test("symlink inside base pointing outside", () => {
  const { root, base } = tree();
  fs.symlinkSync(path.join(root, "secret.txt"), path.join(base, "link.txt"));
  const res = fakeRes();
  makeHandler(base)({ query: { file: "link.txt" } }, res);
  assert.ok(!String(res.out.body ?? "").includes("TOP-SECRET"));
});
