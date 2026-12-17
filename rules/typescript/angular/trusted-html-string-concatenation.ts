import { Component } from "@angular/core";
import { DomSanitizer, SecurityContext } from "@angular/platform-browser";

@Component({ selector: "app-card", template: "" })
export class CardComponent {
  html: any;

  constructor(private sanitizer: DomSanitizer) {}

  buildConcat(name: string) {
    // ruleid: vygl.typescript.angular.trusted-html-string-concatenation
    this.html = this.sanitizer.bypassSecurityTrustHtml("<h1>" + name + "</h1>");
  }

  buildTemplate(name: string) {
    // ruleid: vygl.typescript.angular.trusted-html-string-concatenation
    this.html = this.sanitizer.bypassSecurityTrustHtml(`<h1>${name}</h1>`);
  }

  buildSafe(name: string) {
    const clean = this.sanitizer.sanitize(SecurityContext.HTML, `<h1>${name}</h1>`);
    // ok: vygl.typescript.angular.trusted-html-string-concatenation
    this.html = clean;
  }

  buildSanitizedInterpolation(name: string) {
    // Recommended mitigation applied at the sink: the interpolated value is run
    // through DomSanitizer.sanitize(SecurityContext.HTML, ...) before splicing.
    // ok: vygl.typescript.angular.trusted-html-string-concatenation
    this.html = this.sanitizer.bypassSecurityTrustHtml(
      `<h1>${this.sanitizer.sanitize(SecurityContext.HTML, name)}</h1>`
    );
  }

  buildConstant() {
    // ok: vygl.typescript.angular.trusted-html-string-concatenation
    this.html = this.sanitizer.bypassSecurityTrustHtml("<h1>Welcome</h1>");
  }
}
