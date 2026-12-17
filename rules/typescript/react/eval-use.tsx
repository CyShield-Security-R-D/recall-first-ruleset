import React, { useMemo } from "react";

interface Props {
  expr: string;
  payload: string;
}

export function Calculator({ expr }: Props) {
  // ruleid: vygl.typescript.react.eval-use
  const result = useMemo(() => eval(expr), [expr]);
  return <div>{result}</div>;
}

export function DynamicHandler({ payload }: Props) {
  // ruleid: vygl.typescript.react.eval-use
  const fn = new Function("data", payload);
  return <button onClick={() => fn({})}>run</button>;
}

export function SafeParse({ payload }: Props) {
  // ok: vygl.typescript.react.eval-use
  const data = JSON.parse(payload);
  return <pre>{JSON.stringify(data)}</pre>;
}
