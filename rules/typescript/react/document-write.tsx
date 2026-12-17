import React, { useEffect } from "react";

interface Props {
  banner: string;
}

export function LegacyBanner({ banner }: Props) {
  useEffect(() => {
    // ruleid: vygl.typescript.react.document-write
    document.write(banner);
  }, [banner]);
  return null;
}

export function LegacyBannerLn({ banner }: Props) {
  useEffect(() => {
    // ruleid: vygl.typescript.react.document-write
    document.writeln("<div>" + banner + "</div>");
  }, [banner]);
  return null;
}

export function SafeBanner({ banner }: Props) {
  // ok: vygl.typescript.react.document-write
  return <div>{banner}</div>;
}
