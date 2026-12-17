import React, { useEffect, useRef } from "react";
import DOMPurify from "dompurify";

interface Props {
  content: string;
}

export function RawWidget({ content }: Props) {
  const ref = useRef<HTMLDivElement>(null);
  useEffect(() => {
    if (ref.current) {
      // ruleid: vygl.typescript.react.inner-html-assignment
      ref.current.innerHTML = content;
    }
  }, [content]);
  return <div ref={ref} />;
}

export function SafeWidget({ content }: Props) {
  const ref = useRef<HTMLDivElement>(null);
  useEffect(() => {
    if (ref.current) {
      // ok: vygl.typescript.react.inner-html-assignment
      ref.current.innerHTML = DOMPurify.sanitize(content);
    }
  }, [content]);
  return <div ref={ref} />;
}

export function ClearWidget() {
  const ref = useRef<HTMLDivElement>(null);
  useEffect(() => {
    if (ref.current) {
      // ok: vygl.typescript.react.inner-html-assignment
      ref.current.innerHTML = "";
    }
  }, []);
  return <div ref={ref} />;
}
