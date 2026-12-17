import React, { useEffect } from "react";

interface Props {
  callbackName: string;
}

export function DelayedRunner({ callbackName }: Props) {
  useEffect(() => {
    // ruleid: vygl.typescript.react.settimeout-string-eval
    setTimeout("doStuff_" + callbackName + "()", 500);
  }, [callbackName]);
  return null;
}

export function Poller() {
  useEffect(() => {
    // ruleid: vygl.typescript.react.settimeout-string-eval
    const id = setInterval("refresh()", 1000);
    return () => clearInterval(id);
  }, []);
  return null;
}

export function SafeRunner() {
  useEffect(() => {
    // ok: vygl.typescript.react.settimeout-string-eval
    const id = setTimeout(() => console.log("tick"), 500);
    return () => clearTimeout(id);
  }, []);
  return null;
}
