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
