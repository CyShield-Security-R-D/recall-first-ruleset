import { Component, ElementRef, Renderer2 } from "@angular/core";
import { DomSanitizer, SecurityContext } from "@angular/platform-browser";
import { ActivatedRoute } from "@angular/router";

@Component({ selector: "app-note", template: "" })
export class NoteComponent {
  constructor(
    private renderer: Renderer2,
    private el: ElementRef,
    private route: ActivatedRoute,
    private sanitizer: DomSanitizer,
  ) {}

  renderRaw() {
    const raw = this.route.snapshot.queryParams["note"];
    // ruleid: vygl.typescript.angular.renderer2-set-innerhtml
    this.renderer.setProperty(this.el.nativeElement, "innerHTML", raw);
  }

  renderSanitized() {
    const raw = this.route.snapshot.queryParams["note"];
    const clean = this.sanitizer.sanitize(SecurityContext.HTML, raw);
    // ok: vygl.typescript.angular.renderer2-set-innerhtml
    this.renderer.setProperty(this.el.nativeElement, "innerHTML", clean);
  }

  renderText() {
    const raw = this.route.snapshot.queryParams["note"];
    // ok: vygl.typescript.angular.renderer2-set-innerhtml
    this.renderer.setProperty(this.el.nativeElement, "textContent", raw);
  }

  renderFromInput(evt: Event) {
    const raw = (evt.target as HTMLInputElement).value;
    // ruleid: vygl.typescript.angular.renderer2-set-innerhtml
    this.renderer.setProperty(this.el.nativeElement, "innerHTML", raw);
  }

  renderPurified(evt: Event) {
    const raw = (evt.target as HTMLInputElement).value;
    // ok: vygl.typescript.angular.renderer2-set-innerhtml
    this.renderer.setProperty(this.el.nativeElement, "innerHTML", DOMPurify.sanitize(raw));
  }

  // Not a DOM event: config-shaped object with a .target.value chain must not
  // taint (the old unanchored $EVT.target.value matched any receiver).
  renderFromConfig(widgetConfig: { target: { value: string } }) {
    // ok: vygl.typescript.angular.renderer2-set-innerhtml
    this.renderer.setProperty(this.el.nativeElement, "innerHTML", widgetConfig.target.value);
  }
}

declare const DOMPurify: { sanitize(html: string): string };
