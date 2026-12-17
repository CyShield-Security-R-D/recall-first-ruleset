// jQuery HTML-sink XSS fixtures

const $ = require("jquery");
const DOMPurify = require("dompurify");

// --- .html() ---
function injectHtml() {
  const q = new URLSearchParams(location.search).get("q");
  // ruleid: vygl.javascript.xss.jquery-html-sink
  $("#output").html("<p>" + q + "</p>");
}

// --- .append() ---
function injectAppend() {
  const msg = document.referrer;
  // ruleid: vygl.javascript.xss.jquery-html-sink
  $("body").append("<div>" + msg + "</div>");
}

// --- .prepend() ---
function injectPrepend() {
  const name = window.name;
  // ruleid: vygl.javascript.xss.jquery-html-sink
  $("body").prepend("<h1>" + name + "</h1>");
}

// --- .before() ---
function injectBefore() {
  const hash = location.hash.slice(1);
  // ruleid: vygl.javascript.xss.jquery-html-sink
  $(".target").before("<span>" + hash + "</span>");
}

// --- .after() ---
function injectAfter() {
  const ref = document.URL;
  // ruleid: vygl.javascript.xss.jquery-html-sink
  $(".target").after("<em>" + ref + "</em>");
}

// --- .replaceWith() ---
function injectReplace() {
  const data = new URLSearchParams(location.search).get("data");
  // ruleid: vygl.javascript.xss.jquery-html-sink
  $("#box").replaceWith("<div>" + data + "</div>");
}

// --- .wrap() ---
function injectWrap() {
  const tag = location.hash.slice(1);
  // ruleid: vygl.javascript.xss.jquery-html-sink
  $("p").wrap("<" + tag + ">");
}

// --- $.parseHTML() ---
function injectParseHTML() {
  const src = location.search;
  // ruleid: vygl.javascript.xss.jquery-html-sink
  const nodes = $.parseHTML(src);
  // ruleid: vygl.javascript.xss.jquery-html-sink
  $("body").append(nodes);
}

// --- postMessage ---
window.addEventListener("message", (event) => {
  // ruleid: vygl.javascript.xss.jquery-html-sink
  $("#msg").html(event.data);
});

// --- SAFE: DOMPurify ---
function safeHtml() {
  const q = new URLSearchParams(location.search).get("q");
  // ok: vygl.javascript.xss.jquery-html-sink
  $("#output").html(DOMPurify.sanitize(q));
}

// --- SAFE: .text() ---
function safeText() {
  const q = new URLSearchParams(location.search).get("q");
  // ok: vygl.javascript.xss.jquery-html-sink
  $("#output").text(q);
}

// --- SAFE: constant literal ---
function safeLiteral() {
  // ok: vygl.javascript.xss.jquery-html-sink
  $("body").append("<p>static content</p>");
}
