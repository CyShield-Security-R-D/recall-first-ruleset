import { defineComponent, ref, onMounted } from "vue";
import DOMPurify from "dompurify";

export default defineComponent({
  mounted() {
    const frag = this.$route.query.frag;
    // ruleid: vygl.typescript.vue.insert-adjacent-html-untrusted
    this.$el.insertAdjacentHTML("beforeend", frag);
  },
});

export const Composition = defineComponent({
  setup() {
    const host = ref<HTMLElement | null>(null);
    onMounted(() => {
      const frag = location.hash;
      // ruleid: vygl.typescript.vue.insert-adjacent-html-untrusted
      host.value!.insertAdjacentHTML("afterbegin", frag);
    });
    return { host };
  },
});

export const Writer = defineComponent({
  created() {
    const banner = this.$route.params.banner;
    // ruleid: vygl.typescript.vue.insert-adjacent-html-untrusted
    document.write(banner);
  },
});

export const Safe = defineComponent({
  mounted() {
    const frag = this.$route.query.frag;
    // ok: vygl.typescript.vue.insert-adjacent-html-untrusted
    this.$el.insertAdjacentHTML("beforeend", DOMPurify.sanitize(frag));
  },
});

export const FromEvent = defineComponent({
  methods: {
    onInput(evt: Event) {
      const frag = (evt.target as HTMLInputElement).value;
      // ruleid: vygl.typescript.vue.insert-adjacent-html-untrusted
      this.$el.insertAdjacentHTML("beforeend", frag);
    },
  },
});

// Not a DOM event: config-shaped objects with a .target.value chain must not
// taint (the old unanchored $EVT.target.value matched any receiver).
export const ConfigLookalike = defineComponent({
  mounted() {
    const bannerConfig = { target: { value: "<em>static</em>" } };
    // ok: vygl.typescript.vue.insert-adjacent-html-untrusted
    this.$el.insertAdjacentHTML("beforeend", bannerConfig.target.value);
  },
});
