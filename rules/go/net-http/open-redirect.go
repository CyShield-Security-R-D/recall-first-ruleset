package handlers

import (
	"net/http"
	"strings"
)

func login(w http.ResponseWriter, r *http.Request) {
	next := r.URL.Query().Get("next")
	// ruleid: vygl.go.net-http.open-redirect
	http.Redirect(w, r, next, http.StatusFound)
}

func legacyRedirect(w http.ResponseWriter, r *http.Request) {
	dest := r.FormValue("dest")
	// ruleid: vygl.go.net-http.open-redirect
	w.Header().Set("Location", dest)
	w.WriteHeader(http.StatusMovedPermanently)
}

func loginSafe(w http.ResponseWriter, r *http.Request) {
	dest := "/dashboard"
	switch r.URL.Query().Get("next") {
	case "home":
		dest = "/dashboard"
	case "acct":
		dest = "/account"
	}
	_ = strings.TrimSpace(dest)
	// ok: vygl.go.net-http.open-redirect
	http.Redirect(w, r, dest, http.StatusFound)
}

// Same-shaped method on a non-request config type: not an HTTP source.
type linkConfig struct{}

func (c *linkConfig) FormValue(k string) string { return "/" + k }

func redirectFromConfig(w http.ResponseWriter, c *linkConfig) {
	// ok: vygl.go.net-http.open-redirect
	w.Header().Set("Location", c.FormValue("home"))
}

// Allowlist map lookup breaks the taint before the redirect.
var safeTargets = map[string]string{"home": "/dashboard", "acct": "/account"}

func loginAllowlist(w http.ResponseWriter, r *http.Request) {
	dest := safeTargets[r.URL.Query().Get("next")]
	if dest == "" {
		dest = "/dashboard"
	}
	// ok: vygl.go.net-http.open-redirect
	http.Redirect(w, r, dest, http.StatusFound)
}
