package main

import "net/http"

func setSession(w http.ResponseWriter, id string) {
	// ruleid: vygl.go.go-stdlib.insecure-cookie-flags
	c := &http.Cookie{Name: "session_id", Value: id, Path: "/"}
	http.SetCookie(w, c)
}

func setAuthMissingSecure(w http.ResponseWriter, tok string) {
	// ruleid: vygl.go.go-stdlib.insecure-cookie-flags
	http.SetCookie(w, &http.Cookie{Name: "auth_token", Value: tok, HttpOnly: true})
}

// Safe: a session cookie hardened with HttpOnly + Secure.
func setSessionSafe(w http.ResponseWriter, id string) {
	// ok: vygl.go.go-stdlib.insecure-cookie-flags
	c := &http.Cookie{Name: "session_id", Value: id, Path: "/", HttpOnly: true, Secure: true, SameSite: http.SameSiteStrictMode}
	http.SetCookie(w, c)
}

// Safe: a non-sensitive UI preference cookie.
func setTheme(w http.ResponseWriter, theme string) {
	// ok: vygl.go.go-stdlib.insecure-cookie-flags
	http.SetCookie(w, &http.Cookie{Name: "theme", Value: theme})
}
