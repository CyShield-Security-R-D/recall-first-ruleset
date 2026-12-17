import { Component } from "@angular/core";
import { HttpClient } from "@angular/common/http";
import { ActivatedRoute } from "@angular/router";

const ALLOWED = "https://api.example.com/resource";

@Component({ selector: "app-fetch", template: "" })
export class FetchComponent {
  constructor(private http: HttpClient, private route: ActivatedRoute) {}

  loadFromQuery() {
    const target = this.route.snapshot.queryParams["url"];
    // ruleid: vygl.typescript.angular.httpclient-ssrf-untrusted-url
    return this.http.get(target);
  }

  proxyPost() {
    const target = this.route.snapshot.paramMap.get("endpoint") as string;
    // ruleid: vygl.typescript.angular.httpclient-ssrf-untrusted-url
    return this.http.post(target, { ping: true });
  }

  proxyPut() {
    const target = this.route.snapshot.queryParamMap.get("target") as string;
    // ruleid: vygl.typescript.angular.httpclient-ssrf-untrusted-url
    return this.http.put(target, {});
  }

  proxyPatch() {
    const target = this.route.snapshot.params["url"];
    // ruleid: vygl.typescript.angular.httpclient-ssrf-untrusted-url
    return this.http.patch(target, {});
  }

  proxyDelete() {
    const target = this.route.snapshot.queryParams["endpoint"];
    // ruleid: vygl.typescript.angular.httpclient-ssrf-untrusted-url
    return this.http.delete(target);
  }

  proxyHead() {
    const target = this.route.snapshot.queryParams["url"];
    // ruleid: vygl.typescript.angular.httpclient-ssrf-untrusted-url
    return this.http.head(target);
  }

  proxyRequest() {
    const target = this.route.snapshot.queryParams["url"];
    // ruleid: vygl.typescript.angular.httpclient-ssrf-untrusted-url
    return this.http.request("GET", target);
  }

  proxyJsonp() {
    const target = this.route.snapshot.queryParams["src"];
    // ruleid: vygl.typescript.angular.httpclient-ssrf-untrusted-url
    return this.http.jsonp(target, "callback");
  }

  fromInputEvent(evt: Event) {
    const target = (evt.target as HTMLInputElement).value;
    // ruleid: vygl.typescript.angular.httpclient-ssrf-untrusted-url
    return this.http.get(target);
  }

  loadAllowed() {
    // ok: vygl.typescript.angular.httpclient-ssrf-untrusted-url
    return this.http.get(ALLOWED);
  }

  loadConstant() {
    // ok: vygl.typescript.angular.httpclient-ssrf-untrusted-url
    return this.http.post("https://api.example.com/resource", { x: 1 });
  }

  searchEncoded(evt: Event) {
    const term = (evt.target as HTMLInputElement).value;
    // ok: vygl.typescript.angular.httpclient-ssrf-untrusted-url
    return this.http.get("https://api.example.com/search?q=" + encodeURIComponent(term));
  }

  // Not a DOM event: config-shaped object with a .target.value chain must not
  // taint (the old unanchored $EVT.target.value matched any receiver).
  loadFromConfig(endpointConfig: { target: { value: string } }) {
    // ok: vygl.typescript.angular.httpclient-ssrf-untrusted-url
    return this.http.get(endpointConfig.target.value);
  }

  // Not a route: snapshot-shaped members on non-route receivers must not taint
  // (the old unanchored $ROUTE.snapshot.* matched any receiver).
  loadFromStore(store: { snapshot: { queryParams: Record<string, string> } }) {
    // ok: vygl.typescript.angular.httpclient-ssrf-untrusted-url
    return this.http.get(store.snapshot.queryParams["url"]);
  }
}
