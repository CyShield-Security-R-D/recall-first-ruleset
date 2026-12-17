import DOMPurify from 'isomorphic-dompurify';

export default function Page({ searchParams }: { searchParams: { q: string } }) {
  const html = searchParams.q;
  // ruleid: vygl.typescript.nextjs.dangerously-set-inner-html-untrusted
  const node = <div dangerouslySetInnerHTML={{ __html: html }} />;
  return <main>{node}</main>;
}

export function Article({ body }: { body: string }) {
  // ruleid: vygl.typescript.nextjs.dangerously-set-inner-html-untrusted
  const node = <article dangerouslySetInnerHTML={{ __html: body }} />;
  return node;
}

export function SafeArticle({ body }: { body: string }) {
  // ok: vygl.typescript.nextjs.dangerously-set-inner-html-untrusted
  const node = <article dangerouslySetInnerHTML={{ __html: DOMPurify.sanitize(body) }} />;
  return node;
}

export function StaticBanner() {
  // ok: vygl.typescript.nextjs.dangerously-set-inner-html-untrusted
  const node = <div dangerouslySetInnerHTML={{ __html: "<b>Welcome</b>" }} />;
  return node;
}

// Theme CSS assembled in place into a <style> element by iterating a module constant.
const THEMES = { light: "", dark: ".dark" } as const;
export function ChartStyle({ id }: { id: string }) {
  // ok: vygl.typescript.nextjs.dangerously-set-inner-html-untrusted
  return <style dangerouslySetInnerHTML={{ __html: Object.entries(THEMES).map(([theme, prefix]) => `${prefix} [data-chart=${id}] { color-scheme: ${theme}; }`).join("\n") }} />;
}

// The same shape fed by a prop (tenant branding, stored palette): a value such as
// `red;}</style><script>...` breaks out of the element under server rendering.
export function PaletteStyle({ id, colors }: { id: string; colors: Record<string, string> }) {
  // ruleid: vygl.typescript.nextjs.dangerously-set-inner-html-untrusted
  return <style dangerouslySetInnerHTML={{ __html: Object.entries(colors).map(([k, v]) => `[data-chart=${id}] { --color-${k}: ${v}; }`).join("\n") }} />;
}

// A stored "custom CSS" string used as-is: `</style><script>...` closes the element
// when the page is server-rendered.
export function CustomCss({ customCss }: { customCss: string }) {
  // ruleid: vygl.typescript.nextjs.dangerously-set-inner-html-untrusted
  return <style dangerouslySetInnerHTML={{ __html: customCss }} />;
}

export function ChartLegend({ legendHtml }: { legendHtml: string }) {
  // ruleid: vygl.typescript.nextjs.dangerously-set-inner-html-untrusted
  return <section dangerouslySetInnerHTML={{ __html: legendHtml }} />;
}

// Stored CSS lines merely joined are the same stylesheet string as above.
export function CustomCssLines({ cssLines }: { cssLines: string[] }) {
  // ruleid: vygl.typescript.nextjs.dangerously-set-inner-html-untrusted
  return <style dangerouslySetInnerHTML={{ __html: cssLines.join("\n") }} />;
}
