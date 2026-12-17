import { Component } from "@angular/core";

@Component({ selector: "app-frame-bridge", template: "" })
export class FrameBridgeComponent {
  send(frame: Window, payload: Record<string, unknown>) {
    // ruleid: vygl.typescript.angular.postmessage-wildcard-origin
    frame.postMessage(payload, "*");
  }

  sendScoped(frame: Window, payload: Record<string, unknown>) {
    // ok: vygl.typescript.angular.postmessage-wildcard-origin
    frame.postMessage(payload, "https://app.example.com");
  }
}
