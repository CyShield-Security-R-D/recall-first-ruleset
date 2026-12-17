import { defineComponent, ref, onMounted } from "vue";
import DOMPurify from "dompurify";

export default defineComponent({
  mounted() {
    const html = this.$route.query.note;
    // ruleid: vygl.typescript.vue.el-innerhtml-assignment-untrusted
    this.$el.innerHTML = html;
  },
});

export const ViaRef = defineComponent({
  mounted() {
    const html = this.$route.params.body;
    // ruleid: vygl.typescript.vue.el-innerhtml-assignment-untrusted
    this.$refs.panel.innerHTML = html;
  },
});

export const Composition = defineComponent({
  setup() {
    const box = ref<HTMLElement | null>(null);
    onMounted(() => {
      const html = location.hash;
      // ruleid: vygl.typescript.vue.el-innerhtml-assignment-untrusted
      box.value.innerHTML = html;
    });
    return { box };
  },
});

export const Safe = defineComponent({
  mounted() {
    const html = this.$route.query.note;
    // ok: vygl.typescript.vue.el-innerhtml-assignment-untrusted
    this.$el.innerHTML = DOMPurify.sanitize(html);
  },
});

export const SafeText = defineComponent({
  mounted() {
    const html = this.$route.query.note;
    // ok: vygl.typescript.vue.el-innerhtml-assignment-untrusted
    this.$el.textContent = html;
  },
});

export const FromEvent = defineComponent({
  methods: {
    onInput(evt: Event) {
      const html = (evt.target as HTMLInputElement).value;
      // ruleid: vygl.typescript.vue.el-innerhtml-assignment-untrusted
      this.$el.innerHTML = html;
    },
  },
});

// Not a DOM event: config-shaped objects with a .target.value chain must not
// taint (the old unanchored $EVT.target.value matched any receiver).
export const ConfigLookalike = defineComponent({
  mounted() {
    const editorConfig = { target: { value: "<b>preset</b>" } };
    // ok: vygl.typescript.vue.el-innerhtml-assignment-untrusted
    this.$el.innerHTML = editorConfig.target.value;
  },
});
