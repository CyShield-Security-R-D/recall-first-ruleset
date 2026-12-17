import { Injectable } from "@angular/core";

@Injectable({ providedIn: "root" })
export class AuthService {
  saveSession(jwt: string) {
    // ruleid: vygl.typescript.angular.jwt-in-localstorage
    localStorage.setItem("access_token", jwt);
  }

  cacheRefresh(value: string) {
    // ruleid: vygl.typescript.angular.jwt-in-localstorage
    sessionStorage.setItem("refreshToken", value);
  }

  rememberTheme(theme: string) {
    // ok: vygl.typescript.angular.jwt-in-localstorage
    localStorage.setItem("ui-theme", theme);
  }
}
