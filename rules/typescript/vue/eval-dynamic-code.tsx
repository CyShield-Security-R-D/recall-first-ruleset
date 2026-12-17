import { defineComponent } from "vue";

export default defineComponent({
  methods: {
    runExpr(expr: string) {
      // ruleid: vygl.typescript.vue.eval-dynamic-code
      return eval(expr);
    },
    compute() {
      const formula = this.$route.query.f as string;
      // ruleid: vygl.typescript.vue.eval-dynamic-code
      const fn = new Function("x", formula);
      return fn(1);
    },
    globalEval(code: string) {
      // ruleid: vygl.typescript.vue.eval-dynamic-code
      window.eval(code);
    },
    safeParse(json: string) {
      // ok: vygl.typescript.vue.eval-dynamic-code
      return JSON.parse(json);
    },
    constFn() {
      // ok: vygl.typescript.vue.eval-dynamic-code
      return new Function("return 42");
    },
  },
});
