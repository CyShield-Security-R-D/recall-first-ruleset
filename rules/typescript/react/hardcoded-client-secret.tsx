import React from "react";

// ruleid: vygl.typescript.react.hardcoded-client-secret
const apiKey = "sk_live_4eC39HqLyjWDarjtT1zdp7dc";

export function PaymentForm() {
  return <form data-key={apiKey}>pay</form>;
}

// ok: vygl.typescript.react.hardcoded-client-secret
const publicEndpoint = "https://api.example.com/v1";

// ok: vygl.typescript.react.hardcoded-client-secret
const apiKeyFromEnv = import.meta.env.VITE_API_KEY;

export function Config() {
  return (
    <div>
      {publicEndpoint}
      {apiKeyFromEnv}
    </div>
  );
}
