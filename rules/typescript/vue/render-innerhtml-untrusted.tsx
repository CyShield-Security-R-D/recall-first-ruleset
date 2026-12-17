import { defineComponent, h } from "vue";
import DOMPurify from "dompurify";

export default defineComponent({
  props: { bio: String },
  render() {
    const dirty = this.$route.query.html;
    // ruleid: vygl.typescript.vue.render-innerhtml-untrusted
    return h("div", { innerHTML: dirty });
  },
});

export const Comment = defineComponent({
  render() {
    const body = this.$route.params.body;
    // ruleid: vygl.typescript.vue.render-innerhtml-untrusted
    return h("article", { domProps: { innerHTML: body } });
  },
});

export const Safe = defineComponent({
  render() {
    const body = this.$route.query.html;
    // ok: vygl.typescript.vue.render-innerhtml-untrusted
    return h("div", { innerHTML: DOMPurify.sanitize(body) });
  },
});

export const SafeText = defineComponent({
  render() {
    const body = this.$route.query.html;
    // ok: vygl.typescript.vue.render-innerhtml-untrusted
    return h("div", {}, body);
  },
});

export const FromEvent = defineComponent({
  methods: {
    preview(evt: Event) {
      const dirty = (evt.target as HTMLInputElement).value;
      // ruleid: vygl.typescript.vue.render-innerhtml-untrusted
      return h("div", { innerHTML: dirty });
    },
  },
});

// Not a DOM event: config-shaped objects with a .target.value chain must not
// taint (the old unanchored $EVT.target.value matched any receiver).
export function renderFromConfig(widgetConfig: { target: { value: string } }) {
  // ok: vygl.typescript.vue.render-innerhtml-untrusted
  return h("div", { innerHTML: widgetConfig.target.value });
}
