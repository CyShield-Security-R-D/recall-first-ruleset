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

function linearSeparatorLed(input) {
  // A mandatory separator that the repeated alphanumeric class cannot match:
  // each input position has exactly one way to match (linear time).
  // ok: vygl.javascript.redos.vulnerable-regex
  const slug = /^[a-z0-9]+(?:-[a-z0-9]+)*$/;
  // ok: vygl.javascript.redos.vulnerable-regex
  const name = /^[a-zA-Z]+([ '-][a-zA-Z]+)*$/;
  // ok: vygl.javascript.redos.vulnerable-regex
  const ver = /^\d+(\.\d+)*$/;
  return slug.test(input) || name.test(input) || ver.test(input);
}

function ambiguousSeparator(input) {
  // The separator is optional, or is itself matched by the repeated class:
  // the same input can be split in exponentially many ways.
  // ruleid: vygl.javascript.redos.vulnerable-regex
  const r4 = /^(\w+\s?)+$/;
  // ruleid: vygl.javascript.redos.vulnerable-regex
  const r5 = /^(?:-?[a-z0-9-]+)*$/;
  // ruleid: vygl.javascript.redos.vulnerable-regex
  const r6 = /^(-[a-z0-9-]+)*$/;
  return r4.test(input) && r5.test(input) && r6.test(input);
}

function notARegex(x, p, q) {
  // Arithmetic and comments share the `( ... + ... )*` character shape but are
  // not regular expressions: (a+)+ in this comment is prose.
  // ok: vygl.javascript.redos.vulnerable-regex
  const a = (x+1)*2;
  // ok: vygl.javascript.redos.vulnerable-regex
  const b = (p*q)+1;
  return a + b;
}

function regexSourceInString(input) {
  // Regex source kept in a string and compiled later is still a regex.
  // ruleid: vygl.javascript.redos.vulnerable-regex
  const src = "^(\\w+\\s*)+$";
  return new RegExp(src).test(input);
}

function wildcardIsNotASeparator(input) {
  // An unescaped dot matches the letters of the repeated class too, so the
  // input can be split between iterations in many ways.
  // ruleid: vygl.javascript.redos.vulnerable-regex
  const r7 = /^(.[a-z0-9]+)*$/;
  // The escaped dot is a real separator.
  // ok: vygl.javascript.redos.vulnerable-regex
  const r8 = /^[a-z]+(\.[a-z0-9]+)*$/;
  return r7.test(input) || r8.test(input);
}

function regexSourceInTemplateLiteral(input, flags) {
  // ruleid: vygl.javascript.redos.vulnerable-regex
  const src = `^(\\d+\\s*)+$`;
  // Template interpolation next to arithmetic is not regex syntax.
  // ok: vygl.javascript.redos.vulnerable-regex
  const n = (input.length + 1) * 2;
  return new RegExp(src, flags).test(input) && n;
}
