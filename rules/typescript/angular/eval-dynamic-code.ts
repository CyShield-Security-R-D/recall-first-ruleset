import { Component } from "@angular/core";
import { ActivatedRoute } from "@angular/router";

@Component({ selector: "app-calc", template: "" })
export class CalcComponent {
  result: unknown;

  constructor(private route: ActivatedRoute) {}

  runExpr() {
    const expr = this.route.snapshot.queryParams["expr"];
    // ruleid: vygl.typescript.angular.eval-dynamic-code
    this.result = eval(expr);
  }

  compileHandler(body: string) {
    // ruleid: vygl.typescript.angular.eval-dynamic-code
    const fn = new Function("ctx", body);
    return fn(this);
  }

  parseJson(payload: string) {
    // ok: vygl.typescript.angular.eval-dynamic-code
    this.result = JSON.parse(payload);
  }
}
