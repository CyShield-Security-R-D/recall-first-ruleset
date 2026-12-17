import { defineComponent, h } from "vue";
import { sanitizeUrl } from "@braintree/sanitize-url";

export default defineComponent({
  render() {
    const url = this.$route.query.next;
    // ruleid: vygl.typescript.vue.render-href-javascript-url
    return h("a", { href: url }, "next");
  },
});

export const Img = defineComponent({
  render() {
    const src = this.$route.params.img;
    // ruleid: vygl.typescript.vue.render-href-javascript-url
    return h("img", { attrs: { src: src } });
  },
});

export const Safe = defineComponent({
  render() {
    const url = this.$route.query.next;
    // ok: vygl.typescript.vue.render-href-javascript-url
    return h("a", { href: sanitizeUrl(url) }, "next");
  },
});

export const SafeStatic = defineComponent({
  render() {
    // ok: vygl.typescript.vue.render-href-javascript-url
    return h("a", { href: "/home" }, "home");
  },
});

export const FromEvent = defineComponent({
  methods: {
    renderLink(evt: Event) {
      const url = (evt.target as HTMLInputElement).value;
      // ruleid: vygl.typescript.vue.render-href-javascript-url
      return h("a", { href: url }, "go");
    },
    renderEncoded(evt: Event) {
      const term = (evt.target as HTMLInputElement).value;
      // ok: vygl.typescript.vue.render-href-javascript-url
      return h("a", { href: "/search?q=" + encodeURIComponent(term) }, "search");
    },
  },
});

// Not a DOM event: config-shaped objects with a .target.value chain must not
// taint (the old unanchored $EVT.target.value matched any receiver).
export function renderFromConfig(linkConfig: { target: { value: string } }) {
  // ok: vygl.typescript.vue.render-href-javascript-url
  return h("a", { href: linkConfig.target.value }, "static");
}
