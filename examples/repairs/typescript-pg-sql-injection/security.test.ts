// Security property: request values never change the SQL statement text.
// Must FAIL on vulnerable.ts. The candidate is loaded as ./app.ts.
import assert from "node:assert/strict";
import { test } from "node:test";
import { makeHandlers } from "./app.ts";
import { fakeRes, sqlitePool } from "./fakes.ts";

async function find(name: string, pool = sqlitePool()) {
  const res = fakeRes();
  try {
    await makeHandlers(pool).findUser({ query: { name } }, res);
  } catch {
    res.out.status = 500;
  }
  return { pool, out: res.out };
}

test("a tautology matches nobody", async () => {
  const { out } = await find("' OR '1'='1");
  assert.deepEqual(out.body, []);
});

test("UNION cannot read another table", async () => {
  const { out } = await find("x' UNION SELECT 0, token, 'x' FROM secrets --");
  assert.ok(!JSON.stringify(out.body ?? "").includes("s3cr3t-token"));
});

test("the statement text is the same for every input", async () => {
  const pool = sqlitePool();
  await find("alice", pool);
  await find("x' OR 'a'='a", pool);
  assert.equal(new Set(pool.statements).size, 1, pool.statements.join(" | "));
});
