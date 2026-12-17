// Behaviour to preserve: lookups by name return the same rows as before.
// Must PASS on both vulnerable.ts and the repair.
import assert from "node:assert/strict";
import { test } from "node:test";
import { makeHandlers } from "./app.ts";
import { fakeRes, sqlitePool } from "./fakes.ts";

test("finds a user by name", async () => {
  const res = fakeRes();
  await makeHandlers(sqlitePool()).findUser({ query: { name: "alice" } }, res);
  assert.deepEqual(res.out.body, [{ id: 2, name: "alice", role: "user" }]);
});

test("unknown name returns no rows", async () => {
  const res = fakeRes();
  await makeHandlers(sqlitePool()).findUser({ query: { name: "nobody" } }, res);
  assert.deepEqual(res.out.body, []);
});
