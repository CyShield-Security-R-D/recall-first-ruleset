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
