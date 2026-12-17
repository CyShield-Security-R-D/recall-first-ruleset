import { Component } from "@angular/core";
import { ActivatedRoute } from "@angular/router";

@Component({ selector: "app-loader", template: "" })
export class LoaderComponent {
  constructor(private route: ActivatedRoute) {}

  loadFromQuery() {
    const url = this.route.snapshot.queryParams["plugin"];
    const script = document.createElement("script");
    // ruleid: vygl.typescript.angular.dynamic-script-src-untrusted
    script.src = url;
    document.head.appendChild(script);
  }

  loadTrusted() {
    const script = document.createElement("script");
    // ok: vygl.typescript.angular.dynamic-script-src-untrusted
    script.src = "https://cdn.example.com/widget.js";
    document.head.appendChild(script);
  }
}
