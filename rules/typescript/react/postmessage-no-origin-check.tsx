import React, { useEffect, useState } from "react";

export function MessageReceiver() {
  const [data, setData] = useState("");

  useEffect(() => {
    // ruleid: vygl.typescript.react.postmessage-no-origin-check
    window.addEventListener("message", (event) => {
      setData(event.data.payload);
    });
  }, []);

  return <div>{data}</div>;
}

export function SafeMessageReceiver() {
  const [data, setData] = useState("");

  useEffect(() => {
    // ok: vygl.typescript.react.postmessage-no-origin-check
    window.addEventListener("message", (event) => {
      if (event.origin !== "https://trusted.example.com") {
        return;
      }
      setData(event.data.payload);
    });
  }, []);

  return <div>{data}</div>;
}
