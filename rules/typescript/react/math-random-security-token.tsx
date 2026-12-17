import React from "react";

export function useCsrf() {
  // ruleid: vygl.typescript.react.math-random-security-token
  const csrfToken = Math.random().toString(36).slice(2);
  return csrfToken;
}

export function useSecureCsrf() {
  // ok: vygl.typescript.react.math-random-security-token
  const csrfToken = crypto.randomUUID();
  return csrfToken;
}

export function Jitter() {
  // ok: vygl.typescript.react.math-random-security-token
  const delay = Math.random() * 1000;
  return <span>{delay}</span>;
}
