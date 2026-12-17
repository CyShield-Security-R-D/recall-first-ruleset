import { Component } from "@angular/core";
import { DomSanitizer } from "@angular/platform-browser";

@Component({ selector: "app-embed", template: "" })
export class EmbedComponent {
  trusted: any;

  constructor(private sanitizer: DomSanitizer) {}

  setUrl(userUrl: string) {
    // ruleid: vygl.typescript.angular.bypass-security-trust-script-url
    this.trusted = this.sanitizer.bypassSecurityTrustUrl(userUrl);
  }

  setStyle(userStyle: string) {
    // ruleid: vygl.typescript.angular.bypass-security-trust-script-url
    this.trusted = this.sanitizer.bypassSecurityTrustStyle(userStyle);
  }

  setScript(body: string) {
    // ruleid: vygl.typescript.angular.bypass-security-trust-script-url
    this.trusted = this.sanitizer.bypassSecurityTrustScript(body);
  }

  setConstantUrl() {
    // ok: vygl.typescript.angular.bypass-security-trust-script-url
    this.trusted = this.sanitizer.bypassSecurityTrustUrl("https://cdn.example.com/app.js");
  }
}
