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
