import { Component } from "@angular/core";
import { ActivatedRoute } from "@angular/router";

@Component({ selector: "app-link", template: "" })
export class LinkComponent {
  constructor(private route: ActivatedRoute) {}

  buildLink() {
    const target = this.route.snapshot.queryParams["to"];
    const a = document.createElement("a");
    // ruleid: vygl.typescript.angular.anchor-href-untrusted
    a.href = target;
    document.body.appendChild(a);
  }

  buildSafeLink() {
    const a = document.createElement("a");
    // ok: vygl.typescript.angular.anchor-href-untrusted
    a.href = "/dashboard";
    document.body.appendChild(a);
  }
}
