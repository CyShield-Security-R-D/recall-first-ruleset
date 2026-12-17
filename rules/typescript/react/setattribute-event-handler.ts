import { sanitizeUrl } from "@braintree/sanitize-url";

declare const el: HTMLElement;
declare const anchor: HTMLAnchorElement;
declare const handlerCode: string;
declare const userUrl: string;

// ruleid: vygl.typescript.react.setattribute-event-handler
el.setAttribute("onclick", handlerCode);

// ruleid: vygl.typescript.react.setattribute-event-handler
el.setAttribute("onload", handlerCode);

// ruleid: vygl.typescript.react.setattribute-event-handler
el.setAttribute("onerror", handlerCode);

// ruleid: vygl.typescript.react.setattribute-event-handler
anchor.setAttribute("href", userUrl);

// ruleid: vygl.typescript.react.setattribute-event-handler
el.setAttribute("src", userUrl);

// ruleid: vygl.typescript.react.setattribute-event-handler
el.setAttribute("srcdoc", userUrl);

// ok: vygl.typescript.react.setattribute-event-handler
el.setAttribute("onclick", "doSomething()");

// ok: vygl.typescript.react.setattribute-event-handler
anchor.setAttribute("href", sanitizeUrl(userUrl));

// File-download idiom: a blob: object URL created by the page is not attacker-controlled.
export function downloadCsv(rows: string[]) {
  const blob = new Blob([rows.join("\n")], { type: "text/csv" });
  const url = URL.createObjectURL(blob);
  const link = document.createElement("a");
  // ok: vygl.typescript.react.setattribute-event-handler
  link.setAttribute("href", url);
  // ok: vygl.typescript.react.setattribute-event-handler
  link.setAttribute("href", window.URL.createObjectURL(blob));
  link.click();
}

export function downloadFrom(remote: string) {
  const link = document.createElement("a");
  const url = remote;
  // ruleid: vygl.typescript.react.setattribute-event-handler
  link.setAttribute("href", url);
}

// A `let` first set to an object URL and then overwritten with caller data is not
// covered by the object-URL exclusion.
export function downloadOrOpen(blob: Blob, externalUrl: string | undefined) {
  let target = URL.createObjectURL(blob);
  if (externalUrl) {
    target = externalUrl;
  }
  const anchor = document.createElement("a");
  // ruleid: vygl.typescript.react.setattribute-event-handler
  anchor.setAttribute("href", target);
  anchor.click();
}
