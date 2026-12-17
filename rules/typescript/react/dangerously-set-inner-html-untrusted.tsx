import React from "react";
import DOMPurify from "dompurify";

interface Props {
  bio: string;
}

export function ProfileBio({ bio }: Props) {
  // ruleid: vygl.typescript.react.dangerously-set-inner-html-untrusted
  return <div dangerouslySetInnerHTML={{ __html: bio }} />;
}

export function ArticleBody({ body }: { body: string }) {
  // ruleid: vygl.typescript.react.dangerously-set-inner-html-untrusted
  return <article dangerouslySetInnerHTML={{ __html: body }} />;
}

export function CreateElementForm({ html }: { html: string }) {
  // ruleid: vygl.typescript.react.dangerously-set-inner-html-untrusted
  return React.createElement("div", { dangerouslySetInnerHTML: { __html: html } });
}

export function SanitizedBio({ bio }: Props) {
  // ok: vygl.typescript.react.dangerously-set-inner-html-untrusted
  return <div dangerouslySetInnerHTML={{ __html: DOMPurify.sanitize(bio) }} />;
}

export function PlainBio({ bio }: Props) {
  // ok: vygl.typescript.react.dangerously-set-inner-html-untrusted
  return <div>{bio}</div>;
}

export function StaticMarkup() {
  // ok: vygl.typescript.react.dangerously-set-inner-html-untrusted
  return <div dangerouslySetInnerHTML={{ __html: "<b>Welcome</b>" }} />;
}

// Theme CSS assembled in place into a <style> element by iterating a module constant.
const THEMES = { light: "", dark: ".dark" } as const;
export function ChartStyle({ id }: { id: string }) {
  // ok: vygl.typescript.react.dangerously-set-inner-html-untrusted
  return <style dangerouslySetInnerHTML={{ __html: Object.entries(THEMES).map(([theme, prefix]) => `${prefix} [data-chart=${id}] { color-scheme: ${theme}; }`).join("\n") }} />;
}

// The same shape fed by a prop (tenant branding, stored palette): a value such as
// `red;}</style><script>...` breaks out of the element under server rendering.
export function PaletteStyle({ id, colors }: { id: string; colors: Record<string, string> }) {
  // ruleid: vygl.typescript.react.dangerously-set-inner-html-untrusted
  return <style dangerouslySetInnerHTML={{ __html: Object.entries(colors).map(([k, v]) => `[data-chart=${id}] { --color-${k}: ${v}; }`).join("\n") }} />;
}

// A stored "custom CSS" string used as-is: `</style><script>...` closes the element
// when the page is server-rendered.
export function CustomCss({ customCss }: { customCss: string }) {
  // ruleid: vygl.typescript.react.dangerously-set-inner-html-untrusted
  return <style dangerouslySetInnerHTML={{ __html: customCss }} />;
}

export function ChartLegend({ legendHtml }: { legendHtml: string }) {
  // ruleid: vygl.typescript.react.dangerously-set-inner-html-untrusted
  return <section dangerouslySetInnerHTML={{ __html: legendHtml }} />;
}

// Stored CSS lines merely joined are the same stylesheet string as above.
export function CustomCssLines({ cssLines }: { cssLines: string[] }) {
  // ruleid: vygl.typescript.react.dangerously-set-inner-html-untrusted
  return <style dangerouslySetInnerHTML={{ __html: cssLines.join("\n") }} />;
}
