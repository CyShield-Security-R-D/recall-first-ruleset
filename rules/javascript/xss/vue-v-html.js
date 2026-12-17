const { h, createElementVNode } = require("vue");
const DOMPurify = require("dompurify");

// --- Vue 2 render function: createElement with domProps.innerHTML ---
const ComponentBad2 = {
  props: ["bio"],
  render(createElement) {
    // ruleid: vygl.javascript.xss.vue-v-html
    return createElement("div", { domProps: { innerHTML: this.bio } });
  }
};

// --- Vue 3 h() with innerHTML ---
function renderUnsafe(userHtml) {
  // ruleid: vygl.javascript.xss.vue-v-html
  return h("div", { innerHTML: userHtml });
}

// --- createElementVNode ---
function renderUnsafeVNode(content) {
  // ruleid: vygl.javascript.xss.vue-v-html
  return createElementVNode("p", { innerHTML: content });
}

// --- $el.innerHTML in method ---
const ComponentMethod = {
  props: ["rawHtml"],
  methods: {
    injectHtml() {
      // ruleid: vygl.javascript.xss.vue-v-html
      this.$el.innerHTML = this.rawHtml;
    }
  }
};

// --- SAFE: DOMPurify sanitized ---
function renderSafe(userHtml) {
  // ok: vygl.javascript.xss.vue-v-html
  return h("div", { innerHTML: DOMPurify.sanitize(userHtml) });
}

// --- SAFE: constant literal ---
function renderConst() {
  // ok: vygl.javascript.xss.vue-v-html
  return h("div", { innerHTML: "<strong>static</strong>" });
}

// --- SAFE: constant string in createElementVNode ---
function renderConstVNode() {
  // ok: vygl.javascript.xss.vue-v-html
  return createElementVNode("p", { innerHTML: "<em>safe</em>" });
}
