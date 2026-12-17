// DOM XSS sink fixtures

// --- innerHTML ---
function injectInnerHTML() {
  const name = new URLSearchParams(location.search).get("name");
  // ruleid: vygl.javascript.xss.dom-sink
  document.getElementById("out").innerHTML = "<b>" + name + "</b>";
}

// --- outerHTML ---
function injectOuterHTML() {
  const id = location.hash.slice(1);
  // ruleid: vygl.javascript.xss.dom-sink
  document.getElementById("box").outerHTML = "<div>" + id + "</div>";
}

// --- insertAdjacentHTML ---
function injectAdjacent() {
  const q = new URLSearchParams(location.search).get("q");
  // ruleid: vygl.javascript.xss.dom-sink
  document.body.insertAdjacentHTML("beforeend", "<p>" + q + "</p>");
}

// --- document.write ---
function docWrite() {
  const msg = document.referrer;
  // ruleid: vygl.javascript.xss.dom-sink
  document.write("<p>Referred from: " + msg + "</p>");
}

// --- document.writeln ---
function docWriteln() {
  const url = document.URL;
  // ruleid: vygl.javascript.xss.dom-sink
  document.writeln("<p>" + url + "</p>");
}

// --- Range.createContextualFragment ---
function injectFragment() {
  const data = window.name;
  const range = document.createRange();
  // ruleid: vygl.javascript.xss.dom-sink
  const frag = range.createContextualFragment(data);
  document.body.appendChild(frag);
}

// --- DOMParser ---
function injectParser() {
  const src = location.search;
  const parser = new DOMParser();
  // ruleid: vygl.javascript.xss.dom-sink
  const doc2 = parser.parseFromString(src, "text/html");
  document.body.appendChild(doc2.body.firstChild);
}

// --- el.srcdoc ---
function injectSrcdoc() {
  const hash = location.hash;
  // ruleid: vygl.javascript.xss.dom-sink
  document.getElementById("frame").srcdoc = hash;
}

// --- el.style ---
function injectStyle() {
  const color = new URLSearchParams(location.search).get("color");
  // ruleid: vygl.javascript.xss.dom-sink
  document.getElementById("box").style = "color:" + color;
}

// --- postMessage source ---
window.addEventListener("message", (event) => {
  // ruleid: vygl.javascript.xss.dom-sink
  document.getElementById("msg").innerHTML = event.data;
});

// --- localStorage source ---
function fromStorage() {
  const cached = localStorage.getItem("userHtml");
  // ruleid: vygl.javascript.xss.dom-sink
  document.getElementById("content").innerHTML = cached;
}

// --- cookie source ---
function fromCookie() {
  const theme = document.cookie;
  // ruleid: vygl.javascript.xss.dom-sink
  document.getElementById("theme").innerHTML = theme;
}

// --- SAFE: DOMPurify ---
function safeInnerHTML() {
  const name = new URLSearchParams(location.search).get("name");
  // ok: vygl.javascript.xss.dom-sink
  document.getElementById("out").innerHTML = DOMPurify.sanitize("<b>" + name + "</b>");
}

// --- SAFE: textContent ---
function safeText() {
  const name = new URLSearchParams(location.search).get("name");
  const el = document.getElementById("out");
  // ok: vygl.javascript.xss.dom-sink
  el.textContent = name;
}

// --- SAFE: constant literal ---
function safeLiteral() {
  // ok: vygl.javascript.xss.dom-sink
  document.getElementById("out").innerHTML = "<strong>Static content</strong>";
}
