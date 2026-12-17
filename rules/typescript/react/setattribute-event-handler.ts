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
