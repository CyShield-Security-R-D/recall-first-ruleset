import { Component, ElementRef } from "@angular/core";
import { DomSanitizer, SecurityContext } from "@angular/platform-browser";
import { ActivatedRoute } from "@angular/router";

@Component({ selector: "app-preview", template: "" })
export class PreviewComponent {
  safeHtml: any;

  constructor(private sanitizer: DomSanitizer, private route: ActivatedRoute) {}

  renderFromQuery() {
    const raw = this.route.snapshot.queryParams["bio"];
    // ruleid: vygl.typescript.angular.bypass-security-trust-html-untrusted
    this.safeHtml = this.sanitizer.bypassSecurityTrustHtml(raw);
  }

  renderFromParam() {
    const raw = this.route.snapshot.paramMap.get("note");
    // ruleid: vygl.typescript.angular.bypass-security-trust-html-untrusted
    this.safeHtml = this.sanitizer.bypassSecurityTrustResourceUrl(raw as string);
  }

  renderFromHash() {
    const raw = location.hash;
    // ruleid: vygl.typescript.angular.bypass-security-trust-html-untrusted
    this.safeHtml = this.sanitizer.bypassSecurityTrustHtml(raw);
  }

  renderFromStorage() {
    const raw = localStorage.getItem("draft") ?? "";
    // ruleid: vygl.typescript.angular.bypass-security-trust-html-untrusted
    this.safeHtml = this.sanitizer.bypassSecurityTrustHtml(raw);
  }

  renderSanitized() {
    const raw = this.route.snapshot.queryParams["bio"];
    const clean = this.sanitizer.sanitize(SecurityContext.HTML, raw);
    // ok: vygl.typescript.angular.bypass-security-trust-html-untrusted
    this.safeHtml = this.sanitizer.bypassSecurityTrustHtml(clean as string);
  }

  renderConstant() {
    // ok: vygl.typescript.angular.bypass-security-trust-html-untrusted
    this.safeHtml = this.sanitizer.bypassSecurityTrustHtml("<b>Welcome</b>");
  }
}
