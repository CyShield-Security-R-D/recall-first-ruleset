import { defineComponent, h } from "vue";
import { pick } from "lodash-es";

export default defineComponent({
  render() {
    const attrs = this.$route.query;
    // ruleid: vygl.typescript.vue.render-spread-untrusted-props
    return h("div", attrs, "content");
  },
});

export const FromApi = defineComponent({
  async setup() {
    const resp = await fetch("/cfg");
    const cfg = (await resp).data;
    return () =>
      // ruleid: vygl.typescript.vue.render-spread-untrusted-props
      h("span", cfg);
  },
});

export const Safe = defineComponent({
  render() {
    const attrs = this.$route.query;
    // ok: vygl.typescript.vue.render-spread-untrusted-props
    return h("div", pick(attrs, ["title", "id"]), "content");
  },
});

export const SafeLiteral = defineComponent({
  render() {
    // ok: vygl.typescript.vue.render-spread-untrusted-props
    return h("div", { title: "static" }, "content");
  },
});
