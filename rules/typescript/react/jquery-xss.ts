import $ from "jquery";
import DOMPurify from "dompurify";

declare const userHtml: string;
declare const snippet: string;
declare const markup: string;

// ruleid: vygl.typescript.react.jquery-xss
$("body").html(userHtml);

// ruleid: vygl.typescript.react.jquery-xss
$("#feed").append(snippet);

// ruleid: vygl.typescript.react.jquery-xss
$(".container").prepend(markup);

// ruleid: vygl.typescript.react.jquery-xss
$(".item").before(snippet);

// ruleid: vygl.typescript.react.jquery-xss
$(".item").after(snippet);

// ruleid: vygl.typescript.react.jquery-xss
$(".old").replaceWith(userHtml);

// ruleid: vygl.typescript.react.jquery-xss
$.parseHTML(userHtml, document);

// ruleid: vygl.typescript.react.jquery-xss
$.globalEval(snippet);

// ok: vygl.typescript.react.jquery-xss
$("body").html(DOMPurify.sanitize(userHtml));

// ok: vygl.typescript.react.jquery-xss
$("body").html("<b>Welcome</b>");

declare const cheerio: any;

// cheerio: `$` is a server-side document handle; nothing is inserted into a live DOM.
export function rewriteMarkup(markupIn: string, extra: string): string {
  const $ = cheerio.load(markupIn);
  // ok: vygl.typescript.react.jquery-xss
  $("body").append(extra);
  return $.html();
}

// `.append(...)` on non-jQuery receivers (URLSearchParams, FormData, DOM nodes) is not this sink.
export function buildQuery(term: string, form: FormData) {
  const params = new URLSearchParams();
  // ok: vygl.typescript.react.jquery-xss
  params.append("q", term);
  // ok: vygl.typescript.react.jquery-xss
  form.append("q", term);
  return params;
}

declare function load(file: string): any;

// An unrelated `load(...)` helper does not turn `$` into a cheerio handle.
export function renderPanel(userHtml: string, file: string) {
  const settings = load(file);
  // ruleid: vygl.typescript.react.jquery-xss
  $("#panel").append(userHtml);
  return settings;
}
