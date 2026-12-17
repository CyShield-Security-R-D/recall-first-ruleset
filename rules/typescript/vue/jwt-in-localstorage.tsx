import { defineComponent } from "vue";

export default defineComponent({
  methods: {
    saveSession(jwt: string) {
      // ruleid: vygl.typescript.vue.jwt-in-localstorage
      localStorage.setItem("authToken", jwt);
    },
    saveRefresh(rt: string) {
      // ruleid: vygl.typescript.vue.jwt-in-localstorage
      sessionStorage.setItem("refresh_token", rt);
    },
    bracketStore(jwt: string) {
      // ruleid: vygl.typescript.vue.jwt-in-localstorage
      localStorage["access_token"] = jwt;
    },
    saveTheme(theme: string) {
      // ok: vygl.typescript.vue.jwt-in-localstorage
      localStorage.setItem("theme", theme);
    },
    saveLocale(locale: string) {
      // ok: vygl.typescript.vue.jwt-in-localstorage
      localStorage.setItem("preferredLocale", locale);
    },
  },
});

declare const describe: any, it: any, expect: any;

export function storagePrefs(mode: string, everyMs: number, tokens: { access: string; refresh: string }) {
  // key names that merely contain "access"/"refresh" are UI preferences
  // ok: vygl.typescript.vue.jwt-in-localstorage
  localStorage.setItem("accessibilityMode", mode);
  // ok: vygl.typescript.vue.jwt-in-localstorage
  localStorage.setItem("refreshInterval", String(everyMs));
  // a literal value is not a runtime credential
  // ok: vygl.typescript.vue.jwt-in-localstorage
  localStorage.setItem("auth_hint", "none");
  // the bare simplejwt-style keys are still tokens
  // ruleid: vygl.typescript.vue.jwt-in-localstorage
  localStorage.setItem("access", tokens.access);
  // ruleid: vygl.typescript.vue.jwt-in-localstorage
  localStorage.setItem("refresh", tokens.refresh);
}

// Unit tests seed storage with fixture tokens; that is not a deployed credential store.
describe("auth", () => {
  it("reads the stored token", () => {
    const fixtureToken = "eyJzdWIiOiJhIn0.sig";
    // ok: vygl.typescript.vue.jwt-in-localstorage
    localStorage.setItem("app_token", fixtureToken);
    expect(localStorage.getItem("app_token")).toBe(fixtureToken);
  });
});

// An access/refresh-style key holding a token value is still credential storage;
// the same key family holding a non-credential value is not.
export function storeScopedTokens(resp: { token: string; access: string; user: string; exp: number }) {
  // ruleid: vygl.typescript.vue.jwt-in-localstorage
  localStorage.setItem(`access:${resp.user}`, resp.token);
  // ruleid: vygl.typescript.vue.jwt-in-localstorage
  sessionStorage.setItem('user_access', resp.access);
  // ok: vygl.typescript.vue.jwt-in-localstorage
  localStorage.setItem('accessExpiry', String(resp.exp));
}

// simplejwt-style pair destructured from the login response and stored under
// access/refresh-style keys; a preference under the same key family is not a token.
const REFRESH_KEY = 'app.refresh';
const STORAGE_KEYS = { access: 'app.access' };
export function storeDestructuredPair(data: { access: string; refresh: string; rate: string }) {
  const { access, refresh, rate } = data;
  // ruleid: vygl.typescript.vue.jwt-in-localstorage
  localStorage.setItem(REFRESH_KEY, refresh);
  // ruleid: vygl.typescript.vue.jwt-in-localstorage
  localStorage.setItem(STORAGE_KEYS.access, access);
  // ok: vygl.typescript.vue.jwt-in-localstorage
  localStorage.setItem('refreshRate', rate);
}
