import React from "react";
import { sanitizeUrl } from "@braintree/sanitize-url";

interface Props {
  link: string;
  avatar: string;
  formTarget: string;
  doc: string;
}

export function UserLink({ link }: Props) {
  // ruleid: vygl.typescript.react.javascript-url-href
  return <a href={link}>profile</a>;
}

// An image source is fetched as an image and never navigated to, so a
// `javascript:` URL in it cannot execute (the earlier `ruleid` expectation
// here was a false positive).
export function Avatar({ avatar }: Props) {
  // ok: vygl.typescript.react.javascript-url-href
  return <img src={avatar} alt="avatar" />;
}

export function Embedded({ link }: Props) {
  // ruleid: vygl.typescript.react.javascript-url-href
  return <iframe src={link} title="embedded" />;
}

export function PreviewFrame({ link }: Props) {
  // ruleid: vygl.typescript.react.javascript-url-href
  return <PreviewWebview src={link} />;
}

export function ObjectData({ link }: Props) {
  // ruleid: vygl.typescript.react.javascript-url-href
  return <object data={link} />;
}

export function Clip({ link }: Props) {
  // ok: vygl.typescript.react.javascript-url-href
  return <audio src={link} controls />;
}

// React 19 form actions: the value is a function, not a URL.
export function ActionForm({ save }: { save: (data: FormData) => Promise<void> }) {
  // ok: vygl.typescript.react.javascript-url-href
  return <form action={async (data: FormData) => { await save(data); }}><button>save</button></form>;
}

export function ActionButton({ save }: { save: (data: FormData) => void }) {
  // ok: vygl.typescript.react.javascript-url-href
  return <button formAction={function (data: FormData) { save(data); }}>save</button>;
}

// srcDoc is an iframe attribute; the same prop name on an unrelated component is not a document sink.
export function DocViewer({ doc }: Props) {
  // ok: vygl.typescript.react.javascript-url-href
  return <SourceViewer srcDoc={doc} />;
}

export function FormTarget({ formTarget }: Props) {
  // ruleid: vygl.typescript.react.javascript-url-href
  return <form action={formTarget}><button>go</button></form>;
}

export function FormButtonAction({ formTarget }: Props) {
  // ruleid: vygl.typescript.react.javascript-url-href
  return <button formAction={formTarget}>submit</button>;
}

export function IframeSrcDoc({ doc }: Props) {
  // ruleid: vygl.typescript.react.javascript-url-href
  return <iframe srcDoc={doc} />;
}

export function SafeLink({ link }: Props) {
  // ok: vygl.typescript.react.javascript-url-href
  return <a href={sanitizeUrl(link)}>profile</a>;
}

export function StaticLink() {
  // ok: vygl.typescript.react.javascript-url-href
  return <a href="https://example.com">home</a>;
}

export function StaticSrc() {
  // ok: vygl.typescript.react.javascript-url-href
  return <img src="/static/logo.png" alt="logo" />;
}

interface AssetProps {
  url: string;
  mediaUrl: string;
  name: string;
}

// Internal asset/object URL bindings: the value is a component-internal
// blob/asset URL produced by the app, not a user-controlled scheme string.
export function AssetImage({ url, name }: AssetProps) {
  // ok: vygl.typescript.react.javascript-url-href
  return <img src={url} alt={name} crossOrigin="anonymous" />;
}

export function AssetVideo({ mediaUrl }: AssetProps) {
  // ok: vygl.typescript.react.javascript-url-href
  return <video src={mediaUrl} controls />;
}

export function AssetObjectUrl({ url }: AssetProps) {
  const objectUrl = URL.createObjectURL(new Blob([url]));
  // ok: vygl.typescript.react.javascript-url-href
  return <a href={objectUrl}>download</a>;
}

// A frame wrapper component still renders the document it is given.
export function WrappedFrame({ doc }: Props) {
  // ruleid: vygl.typescript.react.javascript-url-href
  return <SandboxFrame srcDoc={doc} />;
}

// An object-literal `action` is a descriptor prop of a dialog component, not a URL;
// the same prop bound to a string on a real form is.
export function ConfirmDelete({ onConfirm }: { onConfirm: () => void }) {
  // ok: vygl.typescript.react.javascript-url-href
  return <ConfirmDialog open action={{ label: "Delete", onConfirm }} />;
}

export function PostTo({ formTarget }: { formTarget: string }) {
  // ruleid: vygl.typescript.react.javascript-url-href
  return <form action={formTarget}><button>go</button></form>;
}
