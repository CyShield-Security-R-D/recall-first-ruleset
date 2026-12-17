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

export function Avatar({ avatar }: Props) {
  // ruleid: vygl.typescript.react.javascript-url-href
  return <img src={avatar} alt="avatar" />;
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
