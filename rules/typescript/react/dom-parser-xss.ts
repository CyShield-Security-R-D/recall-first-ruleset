import DOMPurify from "dompurify";

declare const userHtml: string;
declare const snippet: string;

const parser = new DOMParser();
const range = document.createRange();

// ruleid: vygl.typescript.react.dom-parser-xss
const doc1 = parser.parseFromString(userHtml, "text/html");

// ruleid: vygl.typescript.react.dom-parser-xss
const doc2 = parser.parseFromString(snippet, "text/html");

// ruleid: vygl.typescript.react.dom-parser-xss
const frag1 = range.createContextualFragment(userHtml);

// ruleid: vygl.typescript.react.dom-parser-xss
const frag2 = range.createContextualFragment(snippet);

// ok: vygl.typescript.react.dom-parser-xss
const doc3 = parser.parseFromString("<b>static</b>", "text/html");

// ok: vygl.typescript.react.dom-parser-xss
const frag3 = range.createContextualFragment(DOMPurify.sanitize(userHtml));

// ok: vygl.typescript.react.dom-parser-xss
const doc4 = parser.parseFromString(DOMPurify.sanitize(userHtml), "text/html");
