import type { Directive } from "vue";
import DOMPurify from "dompurify";

export const vRawHtml: Directive = {
  mounted(el: HTMLElement, binding) {
    // ruleid: vygl.typescript.vue.custom-directive-innerhtml
    el.innerHTML = binding.value;
  },
  updated(el: HTMLElement, binding) {
    // ruleid: vygl.typescript.vue.custom-directive-innerhtml
    el.innerHTML = binding.value;
  },
};

export const vMarkup: Directive = {
  // Vue 2 style hook
  inserted(el: HTMLElement, binding: any) {
    // ruleid: vygl.typescript.vue.custom-directive-innerhtml
    el.outerHTML = binding.value;
  },
};

export const vSafeHtml: Directive = {
  mounted(el: HTMLElement, binding) {
    // ok: vygl.typescript.vue.custom-directive-innerhtml
    el.innerHTML = DOMPurify.sanitize(binding.value);
  },
};

export const vText: Directive = {
  mounted(el: HTMLElement, binding) {
    // ok: vygl.typescript.vue.custom-directive-innerhtml
    el.textContent = binding.value;
  },
};
