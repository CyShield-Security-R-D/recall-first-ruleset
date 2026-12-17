import { defineComponent, h } from "vue";

export default defineComponent({
  props: { url: String },
  render() {
    // ruleid: vygl.typescript.vue.render-target-blank-noopener
    return h("a", { href: this.url, target: "_blank" }, "open");
  },
});

export const Attrs = defineComponent({
  props: { url: String },
  render() {
    // ruleid: vygl.typescript.vue.render-target-blank-noopener
    return h("a", { attrs: { href: this.url, target: "_blank" } }, "open");
  },
});

export const Safe = defineComponent({
  props: { url: String },
  render() {
    // ok: vygl.typescript.vue.render-target-blank-noopener
    return h("a", { href: this.url, target: "_blank", rel: "noopener noreferrer" }, "open");
  },
});

export const SameTab = defineComponent({
  props: { url: String },
  render() {
    // ok: vygl.typescript.vue.render-target-blank-noopener
    return h("a", { href: this.url }, "open");
  },
});
