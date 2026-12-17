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
