import { defineComponent } from "vue";

export default defineComponent({
  methods: {
    makeToken() {
      // ruleid: vygl.typescript.vue.insecure-random-token
      const sessionToken = Math.random().toString(36).slice(2);
      return sessionToken;
    },
    makeCsrf() {
      // ruleid: vygl.typescript.vue.insecure-random-token
      const csrfNonce = "n" + Math.random();
      return csrfNonce;
    },
    secureToken() {
      // ok: vygl.typescript.vue.insecure-random-token
      const apiKey = crypto.randomUUID();
      return apiKey;
    },
    jitter() {
      // ok: vygl.typescript.vue.insecure-random-token
      const delay = Math.random() * 1000;
      return delay;
    },
  },
});
