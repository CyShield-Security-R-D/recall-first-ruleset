import { defineComponent } from "vue";

declare function isSafeUrl(u: string): string;

export default defineComponent({
  methods: {
    afterLogin() {
      const next = this.$route.query.next as string;
      // ruleid: vygl.typescript.vue.open-redirect-untrusted
      window.location.href = next;
    },
    routerRedirect() {
      const dest = this.$route.query.to as string;
      // ruleid: vygl.typescript.vue.open-redirect-untrusted
      this.$router.push(dest);
    },
    assignFromHash() {
      const target = location.hash;
      // ruleid: vygl.typescript.vue.open-redirect-untrusted
      location.assign(target);
    },
    safeRedirect() {
      const next = this.$route.query.next as string;
      // ok: vygl.typescript.vue.open-redirect-untrusted
      window.location.href = isSafeUrl(next);
    },
    safeNamed() {
      // ok: vygl.typescript.vue.open-redirect-untrusted
      this.$router.push({ name: "dashboard" });
    },
    goFromInput(evt: Event) {
      const dest = (evt.target as HTMLInputElement).value;
      // ruleid: vygl.typescript.vue.open-redirect-untrusted
      location.assign(dest);
    },
    searchEncoded(evt: Event) {
      const term = (evt.target as HTMLInputElement).value;
      // ok: vygl.typescript.vue.open-redirect-untrusted
      window.location.href = "/search?q=" + encodeURIComponent(term);
    },
    // Not a DOM event: config-shaped objects with a .target.value chain must
    // not taint (the old unanchored $EVT.target.value matched any receiver).
    goFromConfig(linkConfig: { target: { value: string } }) {
      // ok: vygl.typescript.vue.open-redirect-untrusted
      window.location.href = linkConfig.target.value;
    },
  },
});
