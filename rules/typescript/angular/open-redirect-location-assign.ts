import { Component } from "@angular/core";
import { Router } from "@angular/router";
import { ActivatedRoute } from "@angular/router";

@Component({ selector: "app-redirect", template: "" })
export class RedirectComponent {
  constructor(private route: ActivatedRoute, private router: Router) {}

  redirectFromQuery() {
    const next = this.route.snapshot.queryParams["next"];
    // ruleid: vygl.typescript.angular.open-redirect-location-assign
    window.location.href = next;
  }

  popupFromParam() {
    const url = this.route.snapshot.paramMap.get("url") as string;
    // ruleid: vygl.typescript.angular.open-redirect-location-assign
    window.open(url, "_blank");
  }

  safeNavigate() {
    const id = this.route.snapshot.paramMap.get("id");
    // ok: vygl.typescript.angular.open-redirect-location-assign
    this.router.navigate(["/items", id]);
  }

  redirectFromInput(evt: Event) {
    const dest = (evt.target as HTMLInputElement).value;
    // ruleid: vygl.typescript.angular.open-redirect-location-assign
    window.location.assign(dest);
  }

  searchEncoded(evt: Event) {
    const term = (evt.target as HTMLInputElement).value;
    // ok: vygl.typescript.angular.open-redirect-location-assign
    window.location.href = "/search?q=" + encodeURIComponent(term);
  }

  // Not a DOM event: config-shaped object with a .target.value chain must not
  // taint (the old unanchored $EVT.target.value matched any receiver).
  openFromConfig(linkConfig: { target: { value: string } }) {
    // ok: vygl.typescript.angular.open-redirect-location-assign
    window.open(linkConfig.target.value, "_blank");
  }
}
