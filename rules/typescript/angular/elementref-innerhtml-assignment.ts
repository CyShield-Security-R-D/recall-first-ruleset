import { Component, ElementRef } from "@angular/core";
import { DomSanitizer, SecurityContext } from "@angular/platform-browser";
import { ActivatedRoute } from "@angular/router";

@Component({ selector: "app-widget", template: "" })
export class WidgetComponent {
  constructor(
    private el: ElementRef,
    private route: ActivatedRoute,
    private sanitizer: DomSanitizer,
  ) {}

  renderFromUrl() {
    const raw = this.route.snapshot.queryParams["html"];
    // ruleid: vygl.typescript.angular.elementref-innerhtml-assignment
    this.el.nativeElement.innerHTML = raw;
  }

  renderOuter() {
    const raw = this.route.snapshot.paramMap.get("html");
    // ruleid: vygl.typescript.angular.elementref-innerhtml-assignment
    this.el.nativeElement.outerHTML = raw;
  }

  renderFromHash() {
    const raw = location.hash;
    // ruleid: vygl.typescript.angular.elementref-innerhtml-assignment
    this.el.nativeElement.innerHTML = raw;
  }

  renderInsertAdjacent() {
    const raw = this.route.snapshot.queryParams["item"];
    // ruleid: vygl.typescript.angular.elementref-innerhtml-assignment
    this.el.nativeElement.insertAdjacentHTML("beforeend", raw);
  }

  renderFromStorage() {
    const raw = localStorage.getItem("draft") ?? "";
    // ruleid: vygl.typescript.angular.elementref-innerhtml-assignment
    this.el.nativeElement.innerHTML = raw;
  }

  renderSanitized() {
    const raw = this.route.snapshot.queryParams["html"];
    const clean = this.sanitizer.sanitize(SecurityContext.HTML, raw);
    // ok: vygl.typescript.angular.elementref-innerhtml-assignment
    this.el.nativeElement.innerHTML = clean;
  }

  renderText() {
    const raw = this.route.snapshot.queryParams["html"];
    // ok: vygl.typescript.angular.elementref-innerhtml-assignment
    this.el.nativeElement.textContent = raw;
  }
}
