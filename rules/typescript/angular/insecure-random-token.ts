import { Injectable } from "@angular/core";

@Injectable({ providedIn: "root" })
export class TokenService {
  makeCsrfToken(): number {
    // ruleid: vygl.typescript.angular.insecure-random-token
    const csrfToken = Math.random();
    return csrfToken;
  }

  makeSessionId(): number {
    // ruleid: vygl.typescript.angular.insecure-random-token
    const sessionSecret = Math.random();
    return sessionSecret;
  }

  makeStrongToken(): string {
    // ok: vygl.typescript.angular.insecure-random-token
    const secureToken = crypto.randomUUID();
    return secureToken;
  }

  pickColor(): number {
    // ok: vygl.typescript.angular.insecure-random-token
    const index = Math.random();
    return index;
  }
}
