const ejs = require("ejs");
const Handlebars = require("handlebars");
const nunjucks = require("nunjucks");

// --- EJS unescaped output ---
function renderBioUnsafe(bio) {
  // ruleid: vygl.javascript.xss.template-engine-unescaped
  return ejs.render("<div><%- bio %></div>", { bio });
}

function renderNameUnsafe(name) {
  // ruleid: vygl.javascript.xss.template-engine-unescaped
  return ejs.render("<p><%- name %></p>", { name });
}

// --- Handlebars noEscape ---
function compileNoEscape(tmpl) {
  // ruleid: vygl.javascript.xss.template-engine-unescaped
  const fn = Handlebars.compile(tmpl, { noEscape: true });
  return fn({ user: "input" });
}

// --- Handlebars SafeString with dynamic content ---
function safeStringDynamic(userInput) {
  // ruleid: vygl.javascript.xss.template-engine-unescaped
  return new Handlebars.SafeString(userInput);
}

// --- Nunjucks autoescape disabled ---
function configureNunjucksUnsafe() {
  // ruleid: vygl.javascript.xss.template-engine-unescaped
  nunjucks.configure("views", { autoescape: false });
}

// --- SAFE: EJS escaped output ---
function renderBioSafe(bio) {
  // ok: vygl.javascript.xss.template-engine-unescaped
  return ejs.render("<div><%= bio %></div>", { bio });
}

// --- SAFE: Handlebars compile without noEscape ---
function compileDefault(tmpl) {
  // ok: vygl.javascript.xss.template-engine-unescaped
  const fn = Handlebars.compile(tmpl);
  return fn({ user: "input" });
}

// --- SAFE: Handlebars SafeString with constant ---
function safeStringConst() {
  // ok: vygl.javascript.xss.template-engine-unescaped
  return new Handlebars.SafeString("<strong>static</strong>");
}

// --- SAFE: Nunjucks with autoescape enabled (default or explicit) ---
function configureNunjucksSafe() {
  // ok: vygl.javascript.xss.template-engine-unescaped
  nunjucks.configure("views", { autoescape: true });
}
