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

declare const svgText: string;
declare const xmlText: string;
declare const mime: DOMParserSupportedType;

// An XML/SVG document that is only read (never inserted into the page) is inert.
export function readViewBox() {
  // ok: vygl.typescript.react.dom-parser-xss
  const svgDoc = new DOMParser().parseFromString(svgText, "image/svg+xml");
  // ok: vygl.typescript.react.dom-parser-xss
  const xmlDoc = parser.parseFromString(xmlText, "application/xml");
  return [svgDoc.documentElement.getAttribute("viewBox"), xmlDoc.documentElement.tagName];
}

// a non-literal MIME type may still be text/html
// ruleid: vygl.typescript.react.dom-parser-xss
const anyDoc = parser.parseFromString(snippet, mime);

// SVG parsed and then inserted into the live document: inline handlers run on insertion.
export function mountInlineSvg(host: HTMLElement, markup: string) {
  // ruleid: vygl.typescript.react.dom-parser-xss
  const parsed = new DOMParser().parseFromString(markup, "image/svg+xml");
  host.appendChild(parsed.documentElement);
}

export function mountInlineSvgDirect(host: HTMLElement, markup: string) {
  // ruleid: vygl.typescript.react.dom-parser-xss
  host.replaceChildren(new DOMParser().parseFromString(markup, "image/svg+xml").documentElement);
}
