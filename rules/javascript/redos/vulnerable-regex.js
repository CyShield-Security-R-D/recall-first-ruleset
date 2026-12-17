// Catastrophic-backtracking regex literals (nested quantifiers) — ReDoS.

function check(input) {
  // ruleid: vygl.javascript.redos.vulnerable-regex
  const r1 = /([0-9]+)+#/;
  // ruleid: vygl.javascript.redos.vulnerable-regex
  const r2 = /(a+)+$/;
  // ruleid: vygl.javascript.redos.vulnerable-regex
  const r3 = new RegExp("(\\d+)*");
  return r1.test(input) && r2.test(input) && r3.test(input);
}

function safe(input) {
  // ok: vygl.javascript.redos.vulnerable-regex
  const linear = /[0-9]+#/;
  return linear.test(input);
}
