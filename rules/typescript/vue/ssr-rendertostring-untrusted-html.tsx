import { createSSRApp } from "vue";
import { renderToString } from "vue/server-renderer";

export async function handler(req: any, res: any) {
  const userTpl = req.query.layout;
  // ruleid: vygl.typescript.vue.ssr-rendertostring-untrusted-html
  const app = createSSRApp({ template: userTpl });
  const html = await renderToString(app);
  res.send(html);
}

export async function reflect(req: any, res: any) {
  const name = req.query.name;
  // ruleid: vygl.typescript.vue.ssr-rendertostring-untrusted-html
  res.send(`<!doctype html><body><h1>${name}</h1></body>`);
}

export async function safeHandler(req: any, res: any) {
  const name = req.query.name;
  // ok: vygl.typescript.vue.ssr-rendertostring-untrusted-html
  const app = createSSRApp({ template: "<h1>{{ name }}</h1>", data: () => ({ name }) });
  const html = await renderToString(app);
  // ok: vygl.typescript.vue.ssr-rendertostring-untrusted-html
  res.send(`<!doctype html><body>${escapeHtml(html)}</body>`);
}

export async function headerReflect(req: any, res: any) {
  const host = req.headers["x-forwarded-host"];
  // ruleid: vygl.typescript.vue.ssr-rendertostring-untrusted-html
  res.send(`<!doctype html><base href="https://${host}/">`);
}

// Header lookups on non-request objects (HTTP client configs, fetch
// responses) must not taint (the old unanchored $REQ.headers[...] matched
// any receiver).
export async function clientConfigLookalike(axiosConfig: any, res: any) {
  const tracing = axiosConfig.headers["x-trace-id"];
  // ok: vygl.typescript.vue.ssr-rendertostring-untrusted-html
  res.send(`<!doctype html><body>trace ${tracing}</body>`);
}

declare function escapeHtml(s: string): string;
