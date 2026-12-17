import DOMPurify from "dompurify";

declare const html: string;
declare const el: HTMLElement;
declare const divRef: { current: HTMLDivElement | null };

// ruleid: vygl.typescript.react.inner-html-assignment
el.innerHTML = html;

// ruleid: vygl.typescript.react.inner-html-assignment
el.outerHTML = html;

// ruleid: vygl.typescript.react.inner-html-assignment
el.insertAdjacentHTML("beforeend", html);

// ruleid: vygl.typescript.react.inner-html-assignment
divRef.current!.innerHTML = html;

// ok: vygl.typescript.react.inner-html-assignment
el.innerHTML = DOMPurify.sanitize(html);

// ok: vygl.typescript.react.inner-html-assignment
el.textContent = html;

// ok: vygl.typescript.react.inner-html-assignment
el.innerHTML = "<b>static content</b>";
