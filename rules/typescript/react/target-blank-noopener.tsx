import React from "react";

interface Props {
  url: string;
}

export function ExternalLink({ url }: Props) {
  // ruleid: vygl.typescript.react.target-blank-noopener
  return <a href={url} target="_blank">open</a>;
}

export function SafeExternalLink({ url }: Props) {
  // ok: vygl.typescript.react.target-blank-noopener
  return <a href={url} target="_blank" rel="noopener noreferrer">open</a>;
}

export function SameTabLink({ url }: Props) {
  // ok: vygl.typescript.react.target-blank-noopener
  return <a href={url}>open</a>;
}
