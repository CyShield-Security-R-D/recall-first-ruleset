import { Component, ElementRef } from "@angular/core";
import { DomSanitizer, SecurityContext } from "@angular/platform-browser";
import { ActivatedRoute } from "@angular/router";

@Component({ selector: "app-feed", template: "" })
export class FeedComponent {
  constructor(
    private el: ElementRef,
    private route: ActivatedRoute,
    private sanitizer: DomSanitizer,
  ) {}

  appendRaw() {
    const raw = this.route.snapshot.queryParams["item"];
    // ruleid: vygl.typescript.angular.insert-adjacent-html-untrusted
    this.el.nativeElement.insertAdjacentHTML("beforeend", raw);
  }

  appendSanitized() {
    const raw = this.route.snapshot.queryParams["item"];
    const clean = this.sanitizer.sanitize(SecurityContext.HTML, raw) ?? "";
    // ok: vygl.typescript.angular.insert-adjacent-html-untrusted
    this.el.nativeElement.insertAdjacentHTML("beforeend", clean);
  }

  appendFromInput(evt: Event) {
    const raw = (evt.target as HTMLInputElement).value;
    // ruleid: vygl.typescript.angular.insert-adjacent-html-untrusted
    this.el.nativeElement.insertAdjacentHTML("beforeend", raw);
  }

  appendPurified(evt: Event) {
    const raw = (evt.target as HTMLInputElement).value;
    // ok: vygl.typescript.angular.insert-adjacent-html-untrusted
    this.el.nativeElement.insertAdjacentHTML("beforeend", DOMPurify.sanitize(raw));
  }

  // Not a DOM event: config-shaped object with a .target.value chain must not
  // taint (the old unanchored $EVT.target.value matched any receiver).
  appendFromConfig(chartConfig: { target: { value: string } }) {
    // ok: vygl.typescript.angular.insert-adjacent-html-untrusted
    this.el.nativeElement.insertAdjacentHTML("beforeend", chartConfig.target.value);
  }
}

declare const DOMPurify: { sanitize(html: string): string };
