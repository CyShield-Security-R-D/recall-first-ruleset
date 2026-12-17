import { Component } from "@angular/core";
import { ActivatedRoute } from "@angular/router";

@Component({ selector: "app-banner", template: "" })
export class BannerComponent {
  constructor(private route: ActivatedRoute) {}

  showFromQuery() {
    const msg = this.route.snapshot.queryParams["msg"];
    // ruleid: vygl.typescript.angular.document-write-untrusted
    document.write(msg);
  }

  showFromHash() {
    const frag = window.location.hash;
    // ruleid: vygl.typescript.angular.document-write-untrusted
    document.writeln("<div>" + frag + "</div>");
  }

  showStatic() {
    // ok: vygl.typescript.angular.document-write-untrusted
    document.write("<div>Loading...</div>");
  }
}
