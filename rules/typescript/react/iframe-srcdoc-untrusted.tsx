import React from "react";
import DOMPurify from "dompurify";

interface Props {
  preview: string;
}

export function PreviewFrame({ preview }: Props) {
  // ruleid: vygl.typescript.react.iframe-srcdoc-untrusted
  return <iframe srcDoc={preview} title="preview" />;
}

export function SafePreviewFrame({ preview }: Props) {
  // ok: vygl.typescript.react.iframe-srcdoc-untrusted
  return <iframe srcDoc={DOMPurify.sanitize(preview)} sandbox="" title="preview" />;
}

export function StaticFrame() {
  // ok: vygl.typescript.react.iframe-srcdoc-untrusted
  return <iframe srcDoc={"<p>hello</p>"} sandbox="" title="static" />;
}
