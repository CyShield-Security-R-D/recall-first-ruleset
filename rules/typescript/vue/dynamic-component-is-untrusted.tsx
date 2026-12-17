import { defineComponent, h, resolveComponent, resolveDynamicComponent } from "vue";
import { COMPONENTS } from "./registry";

export default defineComponent({
  render() {
    const name = this.$route.query.view;
    // ruleid: vygl.typescript.vue.dynamic-component-is-untrusted
    return h(resolveComponent(name));
  },
});

export const Dynamic = defineComponent({
  render() {
    const name = this.$route.params.widget;
    // ruleid: vygl.typescript.vue.dynamic-component-is-untrusted
    return h(resolveDynamicComponent(name));
  },
});

export const DirectTag = defineComponent({
  render() {
    const tag = location.hash;
    // ruleid: vygl.typescript.vue.dynamic-component-is-untrusted
    return h(tag, {}, "content");
  },
});

export const Safe = defineComponent({
  render() {
    const name = this.$route.query.view;
    // ok: vygl.typescript.vue.dynamic-component-is-untrusted
    return h(COMPONENTS[name]);
  },
});

export const SafeStatic = defineComponent({
  render() {
    // ok: vygl.typescript.vue.dynamic-component-is-untrusted
    return h("div", {}, "hello");
  },
});

export const FromEvent = defineComponent({
  methods: {
    onInput(evt: Event) {
      const name = (evt.target as HTMLInputElement).value;
      // ruleid: vygl.typescript.vue.dynamic-component-is-untrusted
      return h(resolveComponent(name));
    },
  },
});

// Not a DOM event: config-shaped objects with a .target.value chain must not
// taint (the old unanchored $EVT.target.value matched any receiver).
export function renderFromConfig(widgetConfig: { target: { value: string } }) {
  // ok: vygl.typescript.vue.dynamic-component-is-untrusted
  return h(widgetConfig.target.value);
}
