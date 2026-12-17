import React from "react";

interface Props {
  next: string;
}

export function RedirectButton({ next }: Props) {
  const go = () => {
    // ruleid: vygl.typescript.react.open-redirect-location-assign
    window.location.href = next;
  };
  return <button onClick={go}>continue</button>;
}

export function ReplaceButton({ next }: Props) {
  const go = () => {
    // ruleid: vygl.typescript.react.open-redirect-location-assign
    window.location.replace(next);
  };
  return <button onClick={go}>continue</button>;
}

export function SafeRedirect() {
  const go = () => {
    // ok: vygl.typescript.react.open-redirect-location-assign
    window.location.href = "/dashboard";
  };
  return <button onClick={go}>home</button>;
}

export function FilteredList({ filterParam, next }: { filterParam: string; next: string }) {
  const go = () => {
    // ok: vygl.typescript.react.open-redirect-location-assign
    window.location.href = `/admin/custom-rules?filters=${filterParam}`;
    // ok: vygl.typescript.react.open-redirect-location-assign
    window.location.assign("/search?q=" + encodeURIComponent(filterParam));
    // ok: vygl.typescript.react.open-redirect-location-assign
    location.href = `?tab=${filterParam}`;
    // a bare slash prefix can become protocol-relative ("//evil.example")
    // ruleid: vygl.typescript.react.open-redirect-location-assign
    window.location.href = `/${next}`;
    // ruleid: vygl.typescript.react.open-redirect-location-assign
    window.location.href = "/" + next;
    // ruleid: vygl.typescript.react.open-redirect-location-assign
    window.location.href = `${next}/admin/home`;
    // ruleid: vygl.typescript.react.open-redirect-location-assign
    window.location.href = `//cdn.example.com/${next}`;
  };
  return <button onClick={go}>filter</button>;
}
