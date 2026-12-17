import { defineComponent, ref, onMounted } from "vue";
import { sanitizeUrl } from "@braintree/sanitize-url";

export default defineComponent({
  mounted() {
    const url = this.$route.query.next;
    const a = this.$el as HTMLAnchorElement;
    // ruleid: vygl.typescript.vue.setattribute-url-untrusted
    a.setAttribute("href", url);
  },
});

export const Frame = defineComponent({
  setup() {
    const iframe = ref<HTMLIFrameElement | null>(null);
    onMounted(() => {
      const doc = location.hash;
      // ruleid: vygl.typescript.vue.setattribute-url-untrusted
      iframe.value!.setAttribute("srcdoc", doc);
    });
    return { iframe };
  },
});

export const Safe = defineComponent({
  mounted() {
    const url = this.$route.query.next;
    const a = this.$el as HTMLAnchorElement;
    // ok: vygl.typescript.vue.setattribute-url-untrusted
    a.setAttribute("href", sanitizeUrl(url));
  },
});

export const SafeConst = defineComponent({
  mounted() {
    const a = this.$el as HTMLAnchorElement;
    // ok: vygl.typescript.vue.setattribute-url-untrusted
    a.setAttribute("href", "/dashboard");
  },
});

export const FromEvent = defineComponent({
  methods: {
    setLink(evt: Event) {
      const url = (evt.target as HTMLInputElement).value;
      const a = this.$el as HTMLAnchorElement;
      // ruleid: vygl.typescript.vue.setattribute-url-untrusted
      a.setAttribute("href", url);
    },
    setEncoded(evt: Event) {
      const term = (evt.target as HTMLInputElement).value;
      const a = this.$el as HTMLAnchorElement;
      // ok: vygl.typescript.vue.setattribute-url-untrusted
      a.setAttribute("href", "/search?q=" + encodeURIComponent(term));
    },
    // Not a DOM event: config-shaped objects with a .target.value chain must
    // not taint (the old unanchored $EVT.target.value matched any receiver).
    setFromConfig(linkConfig: { target: { value: string } }) {
      const a = this.$el as HTMLAnchorElement;
      // ok: vygl.typescript.vue.setattribute-url-untrusted
      a.setAttribute("href", linkConfig.target.value);
    },
  },
});
