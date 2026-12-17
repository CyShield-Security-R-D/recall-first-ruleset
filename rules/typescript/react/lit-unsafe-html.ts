import { unsafeHTML } from "lit/directives/unsafe-html.js";
import { html } from "lit";
import DOMPurify from "dompurify";

declare const userContent: string;
declare const fetchedHtml: string;

// ruleid: vygl.typescript.react.lit-unsafe-html
const t1 = html`<div>${unsafeHTML(userContent)}</div>`;

// ruleid: vygl.typescript.react.lit-unsafe-html
const t2 = html`<section>${unsafeHTML(fetchedHtml)}</section>`;

// ok: vygl.typescript.react.lit-unsafe-html
const t3 = html`<div>${unsafeHTML(DOMPurify.sanitize(userContent))}</div>`;

// ok: vygl.typescript.react.lit-unsafe-html
const t4 = html`<div>${unsafeHTML("<b>static</b>")}</div>`;
