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

// A cookie attached to an OUTBOUND client request carries only name=value;
// Secure / HttpOnly are Set-Cookie response attributes and do not apply.
func callUpstream(sessionToken string) (*http.Response, error) {
	req, err := http.NewRequest(http.MethodGet, "https://idp.internal/sessions/whoami", nil)
	if err != nil {
		return nil, err
	}
	// ok: vygl.go.net-http.insecure-cookie
	req.AddCookie(&http.Cookie{
		Name:  "session",
		Value: sessionToken,
	})
	// ok: vygl.go.net-http.insecure-cookie
	extra := &http.Cookie{Name: "tenant", Value: "t1"}
	req.AddCookie(extra)
	return http.DefaultClient.Do(req)
}
