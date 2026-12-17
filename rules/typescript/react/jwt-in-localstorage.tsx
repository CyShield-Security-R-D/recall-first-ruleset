import React from "react";

interface LoginResponse {
  accessToken: string;
  theme: string;
}

export function useAuth() {
  const onLogin = (res: LoginResponse) => {
    // ruleid: vygl.typescript.react.jwt-in-localstorage
    localStorage.setItem("authToken", res.accessToken);
  };

  const savePrefs = (res: LoginResponse) => {
    // ok: vygl.typescript.react.jwt-in-localstorage
    localStorage.setItem("theme", res.theme);
  };

  return { onLogin, savePrefs };
}

export function AuthStatus() {
  return <span>logged in</span>;
}
