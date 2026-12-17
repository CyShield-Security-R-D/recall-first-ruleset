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
