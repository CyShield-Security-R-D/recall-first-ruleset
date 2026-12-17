package handlers

import "net/http"

func setSession(w http.ResponseWriter, token string) {
	// ruleid: vygl.go.net-http.insecure-cookie
	c := &http.Cookie{
		Name:  "session",
		Value: token,
		Path:  "/",
	}
	http.SetCookie(w, c)
}

func setSessionHalf(w http.ResponseWriter, token string) {
	// ruleid: vygl.go.net-http.insecure-cookie
	c := &http.Cookie{
		Name:     "session",
		Value:    token,
		HttpOnly: true,
	}
	http.SetCookie(w, c)
}

func setSessionSafe(w http.ResponseWriter, token string) {
	// ok: vygl.go.net-http.insecure-cookie
	c := &http.Cookie{
		Name:     "session",
		Value:    token,
		Path:     "/",
		Secure:   true,
		HttpOnly: true,
		SameSite: http.SameSiteStrictMode,
	}
	http.SetCookie(w, c)
}
