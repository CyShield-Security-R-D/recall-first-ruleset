// License: MIT (c) GitLab Inc.
const RE2 = require("re2");

module.exports = function (app) {

    const longStr = "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa";
    const optionalFlags = undefined;

    // http://localhost:3000/dos/regex_injection_dos/match/1
    app.post('/dos/regex_injection_dos/match/1', (req, res) => {
        // ruleid: vygl.javascript.dos.non-literal-regexp
        const arr =  longStr.match(req.body.regex)
        res.send("Check server console")
    })

    // http://localhost:3000/dos/regex_injection_dos/match/safe/1
    app.post('/dos/regex_injection_dos/match/safe/1', (req, res) => {
        // ok: vygl.javascript.dos.non-literal-regexp
        const arr =  longStr.match(/a/)
        res.send("Check server console")
    })

    // http://localhost:3000/dos/regex_injection_dos/search/1
    app.post('/dos/regex_injection_dos/search/1', (req, res) => {
        // ruleid: vygl.javascript.dos.non-literal-regexp
        const arr =  longStr.search(req.body.regex)
        res.send("Check server console")
    })

    // http://localhost:3000/dos/regex_injection_dos/search/safe/1
    app.get('/dos/regex_injection_dos/search/safe/1', (req, res) => {
        // ok: vygl.javascript.dos.non-literal-regexp
        const arr =  longStr.search(/a/)
        res.send("Check server console")
    })

    // http://localhost:3000/dos/regex_injection_dos/re2/safe/1
    app.post('/dos/regex_injection_dos/re2/safe/1', (req, res) => {
        // ok: vygl.javascript.dos.non-literal-regexp
        var re = new RE2(req.body.regex)
        re.exec(longStr)
        res.send("Check server console")
    })

    function test_positives_constructor(someVar, obj) {
      // ruleid: vygl.javascript.dos.non-literal-regexp
      nonLiteral1 = new RegExp("double-quoted string" + someVar, optionalFlags)
      // ruleid: vygl.javascript.dos.non-literal-regexp
      nonLiteral2 = new RegExp('single-quoted string' + someVar)
      // ruleid: vygl.javascript.dos.non-literal-regexp
      nonLiteral3 = new RegExp('single-quoted string' + someVar, optionalFlags)
      // ruleid: vygl.javascript.dos.non-literal-regexp
      nonLiteral4 = new RegExp(`template string ${someVar}`)
      // ruleid: vygl.javascript.dos.non-literal-regexp
      nonLiteral5 = new RegExp(`template string ${someVar}`, optionalFlags)
      // ruleid: vygl.javascript.dos.non-literal-regexp
      nonLiteral6 = new RegExp(someVar + "double-quoted string")
      // ruleid: vygl.javascript.dos.non-literal-regexp
      nonLiteral7 = new RegExp(someVar + "double-quoted string", optionalFlags)
      // ruleid: vygl.javascript.dos.non-literal-regexp
      nonLiteral8 = new RegExp(someVar + 'single-quoted string')
      // ruleid: vygl.javascript.dos.non-literal-regexp
      nonLiteral9 = new RegExp(someVar + 'single-quoted string', optionalFlags)
      // ruleid: vygl.javascript.dos.non-literal-regexp
      nonLiteral10 = new RegExp(someVar)
      // ruleid: vygl.javascript.dos.non-literal-regexp
      nonLiteral11 = new RegExp(someVar, optionalFlags)
    }
    
    function test_positives_function(someVar, obj) {
      // ruleid: vygl.javascript.dos.non-literal-regexp
      nonLiteral1 = RegExp("double-quoted string" + someVar, optionalFlags)
      // ruleid: vygl.javascript.dos.non-literal-regexp
      nonLiteral2 = RegExp('single-quoted string' + someVar)
      // ruleid: vygl.javascript.dos.non-literal-regexp
      nonLiteral3 = RegExp('single-quoted string' + someVar, optionalFlags)
      // ruleid: vygl.javascript.dos.non-literal-regexp
      nonLiteral4 = RegExp(`template string ${someVar}`)
      // ruleid: vygl.javascript.dos.non-literal-regexp
      nonLiteral5 = RegExp(`template string ${someVar}`, optionalFlags)
      // ruleid: vygl.javascript.dos.non-literal-regexp
      nonLiteral6 = RegExp(someVar + "double-quoted string")
      // ruleid: vygl.javascript.dos.non-literal-regexp
      nonLiteral7 = RegExp(someVar + "double-quoted string", optionalFlags)
      // ruleid: vygl.javascript.dos.non-literal-regexp
      nonLiteral8 = RegExp(someVar + 'single-quoted string')
      // ruleid: vygl.javascript.dos.non-literal-regexp
      nonLiteral9 = RegExp(someVar + 'single-quoted string', optionalFlags)
      // ruleid: vygl.javascript.dos.non-literal-regexp
      nonLiteral10 = RegExp(someVar)
      // ruleid: vygl.javascript.dos.non-literal-regexp
      nonLiteral11 = RegExp(someVar, optionalFlags)
    }
    
    function test_negatives_constructor() {
      // ok: vygl.javascript.dos.non-literal-regexp
      literal1 = new RegExp('boom')
      // ok: vygl.javascript.dos.non-literal-regexp
      literal2 = new RegExp("boom")
      // ok: vygl.javascript.dos.non-literal-regexp
      literal3 = new RegExp(/pow!/)
    
      // ok: vygl.javascript.dos.non-literal-regexp
      literalWithFlags1 = new RegExp('pew', optionalFlags)
      // ok: vygl.javascript.dos.non-literal-regexp
      literalWithFlags2 = new RegExp("pew", optionalFlags)
      // ok: vygl.javascript.dos.non-literal-regexp
      literalWithFlags3 = new RegExp(/pew!/, optionalFlags)
    }
    
    function test_negatives_function() {
      // ok: vygl.javascript.dos.non-literal-regexp
      literal1 = RegExp('boom')
      // ok: vygl.javascript.dos.non-literal-regexp
      literal2 = RegExp("boom")
      // ok: vygl.javascript.dos.non-literal-regexp
      literal3 = RegExp(/pow!/)
    
      // ok: vygl.javascript.dos.non-literal-regexp
      literalWithFlags1 = RegExp('pew', optionalFlags)
      // ok: vygl.javascript.dos.non-literal-regexp
      literalWithFlags2 = RegExp("pew", optionalFlags)
      // ok: vygl.javascript.dos.non-literal-regexp
      literalWithFlags3 = RegExp(/pew!/, optionalFlags)
    }
    
    function test_negatives_function_var() {
      var text = 'boom';
      // ok: vygl.javascript.dos.non-literal-regexp
      literal1 = RegExp(text)
      // ok: vygl.javascript.dos.non-literal-regexp
      literal2 = RegExp(text + "sd")
    
      var text = 'boom';
      // ok: vygl.javascript.dos.non-literal-regexp
      literalWithFlags1 = new RegExp(text, optionalFlags)
      // ok: vygl.javascript.dos.non-literal-regexp
      literalWithFlags2 = new RegExp(text + "sd", optionalFlags)
    }    
}

// --- precision audit: regex-escaped interpolations, syntax-check-only constructions, literal joins ---
function escapedInline(name, text) {
  // ok: vygl.javascript.dos.non-literal-regexp
  const re = new RegExp('^' + name.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '\\s+([0-9.]+)', 'm');
  return re.exec(text);
}

function escapedLocal(selector, css) {
  const escaped = selector.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
  // ok: vygl.javascript.dos.non-literal-regexp
  return css.match(new RegExp(`^${escaped}\\s*\\{([^}]*)\\}`, "m"));
}

function escapedRaw(label) {
  const escapedLabel = label.replaceAll(/[.*+?^${}()|[\]\\]/g, String.raw`\$&`);
  // ok: vygl.javascript.dos.non-literal-regexp
  return new RegExp(String.raw`^[ \t]*${escapedLabel}[ \t]*:`, "m");
}

const reEscape = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
function escapedHelperArrow(values) {
  // ok: vygl.javascript.dos.non-literal-regexp
  return new RegExp(`(?:${values.map(reEscape).join("|")})`, "gi");
}

function escapedHelperLibrary(word, lodash) {
  // ok: vygl.javascript.dos.non-literal-regexp
  const a = new RegExp(escapeStringRegexp(word), "i");
  // ok: vygl.javascript.dos.non-literal-regexp
  const b = RegExp("\\b" + lodash.escapeRegExp(word) + "\\b");
  // ok: vygl.javascript.dos.non-literal-regexp
  const c = new RegExp(RegExp.escape(word));
  return [a, b, c];
}

function syntaxCheckOnly(pattern) {
  try {
    // ok: vygl.javascript.dos.non-literal-regexp
    new RegExp(pattern);
  } catch {
    return "invalid";
  }
  try {
    // ok: vygl.javascript.dos.non-literal-regexp
    RegExp(pattern);
  } catch (e) {
    return "invalid";
  }
  return null;
}

function builtInTryButUsed(pattern, text) {
  try {
    // ruleid: vygl.javascript.dos.non-literal-regexp
    const re = new RegExp(pattern);
    return re.test(text);
  } catch (e) {
    return false;
  }
}

function literalJoin() {
  // ok: vygl.javascript.dos.non-literal-regexp
  return new RegExp(["foo", "bar"].join(""), "i");
}

function notAnEscape(word, parts) {
  // ruleid: vygl.javascript.dos.non-literal-regexp
  const a = new RegExp(word.replace(/\s+/g, " "));
  // ruleid: vygl.javascript.dos.non-literal-regexp
  const b = new RegExp(escapeHtml(word));
  // ruleid: vygl.javascript.dos.non-literal-regexp
  const c = new RegExp(parts.join("|"));
  return [a, b, c];
}

// --- review pass: limits of the escape exclusion ---
function escapedIntoBracketClass(str, chars) {
  // the idiom escapes for literal position; inside a bracket class `-` stays
  // active, so the caller still shapes the class
  // ruleid: vygl.javascript.dos.non-literal-regexp
  const pattern = new RegExp(`[${chars.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}]+$`, 'g');
  return str.replace(pattern, '');
}

function replaceThatIsNotAnEscape(word) {
  // only whitespace is prefixed with a backslash: quantifiers pass through
  // ruleid: vygl.javascript.dos.non-literal-regexp
  const a = new RegExp(word.replace(/\s/g, '\\$&'));
  // non-global: only the first metacharacter is escaped
  // ruleid: vygl.javascript.dos.non-literal-regexp
  const b = new RegExp(word.replace(/[.*+?^${}()|[\]\\]/, '\\$&'));
  return [a, b];
}

function escapeSetNotVisible(word, someRegex) {
  // the replaced set is not visible here, so the escape cannot be confirmed
  // ruleid: vygl.javascript.dos.non-literal-regexp
  return new RegExp('^' + word.replace(someRegex, '\\$&') + '$');
}

function escapedVariantWithDash(word) {
  // ok: vygl.javascript.dos.non-literal-regexp
  return new RegExp("\\b" + word.replace(/[-\/\\^$*+?.()|[\]{}]/g, "\\$&") + "\\b", "i");
}

// --- review pass 2: an escape covers only the value it was applied to ---
function escapedPrefixRawPattern(req) {
  // ruleid: vygl.javascript.dos.non-literal-regexp
  const a = new RegExp(escapeRegExp(req.query.prefix) + req.query.pattern);
  const escaped = req.query.q.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  // ruleid: vygl.javascript.dos.non-literal-regexp
  const b = new RegExp(`${escaped}|${req.query.raw}`);
  // ok: vygl.javascript.dos.non-literal-regexp
  const c = new RegExp(`${escaped}|${escapeRegExp(req.query.other)}`);
  return [a, b, c];
}
