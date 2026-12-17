// License: MIT (c) JS Foundation and other contributors, https://js.foundation
// Modified for vygl-rules: test annotations changed.
// source: https://github.com/eslint-community/eslint-plugin-security/blob/main/test/detect-new-buffer.js
// hash: edd1ae2

"use strict";
import { Buffer } from "node:buffer";

function test(param) {
  // ok:vygl.javascript.buf.detect-new-buffer
  const good1 = new Buffer("7468697320697320612074c3a97374", "hex");

  // ok:vygl.javascript.buf.detect-new-buffer
  let good2 = new Buffer([0x62, 0x75, 0x66, 0x66, 0x65, 0x72]);

  // ok:vygl.javascript.buf.detect-new-buffer
  var good3 = new Buffer(10);

  // ok:vygl.javascript.buf.detect-new-buffer
  const good4 = new Buffer(good3);

  // ruleid:vygl.javascript.buf.detect-new-buffer
  const bad = new Buffer(param);
}
