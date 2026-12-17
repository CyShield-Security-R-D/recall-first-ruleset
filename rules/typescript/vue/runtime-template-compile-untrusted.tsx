import { createApp, compile } from "vue";

export function mountWidget() {
  const tpl = location.search;
  // ruleid: vygl.typescript.vue.runtime-template-compile-untrusted
  const render = compile(tpl);
  return render;
}

export function dynamicApp() {
  const userTpl = location.hash;
  // ruleid: vygl.typescript.vue.runtime-template-compile-untrusted
  return createApp({ template: userTpl });
}

declare const Vue: any;
export function legacyCompile(props: any) {
  // ruleid: vygl.typescript.vue.runtime-template-compile-untrusted
  return Vue.compile(props.layout);
}

export function safeApp() {
  // ok: vygl.typescript.vue.runtime-template-compile-untrusted
  return createApp({ template: "<div>{{ msg }}</div>", data: () => ({ msg: location.hash }) });
}

export function safeCompile() {
  // ok: vygl.typescript.vue.runtime-template-compile-untrusted
  return compile("<p>static</p>");
}

export function compileFromInput(evt: Event) {
  const tpl = (evt.target as HTMLInputElement).value;
  // ruleid: vygl.typescript.vue.runtime-template-compile-untrusted
  return compile(tpl);
}

// Not a DOM event: config-shaped objects with a .target.value chain must not
// taint (the old unanchored $EVT.target.value matched any receiver).
export function compileFromConfig(themeConfig: { target: { value: string } }) {
  // ok: vygl.typescript.vue.runtime-template-compile-untrusted
  return compile(themeConfig.target.value);
}
