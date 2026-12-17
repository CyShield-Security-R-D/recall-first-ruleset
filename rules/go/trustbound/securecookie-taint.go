package handlers

import (
	"net/http"
	"strconv"

	"github.com/gorilla/securecookie"
)

var sc = securecookie.New(
	securecookie.GenerateRandomKey(64),
	securecookie.GenerateRandomKey(32),
)

// Tainted: raw form value encoded into securecookie
func setRoleCookie(w http.ResponseWriter, r *http.Request) {
	role := r.FormValue("role")
	// ruleid: vygl.go.trustbound.securecookie-taint
	encoded, _ := sc.Encode("user_role", role)
	http.SetCookie(w, &http.Cookie{Name: "user_role", Value: encoded})
}

// Tainted: raw query param encoded into securecookie
func setTenantCookie(w http.ResponseWriter, r *http.Request) {
	tenant := r.URL.Query().Get("tenant")
	// ruleid: vygl.go.trustbound.securecookie-taint
	encoded, _ := sc.Encode("tenant", tenant)
	http.SetCookie(w, &http.Cookie{Name: "tenant", Value: encoded})
}

// Tainted: raw header value encoded into securecookie
func setVersionCookie(w http.ResponseWriter, r *http.Request) {
	v := r.Header.Get("X-Version")
	// ruleid: vygl.go.trustbound.securecookie-taint
	encoded, _ := sc.Encode("version", v)
	http.SetCookie(w, &http.Cookie{Name: "version", Value: encoded})
}

var roleAllowlist = map[string]string{
	"admin":  "admin",
	"user":   "user",
	"viewer": "viewer",
}

// Safe: validated via allowlist map lookup before encoding
func setRoleCookieSafe(w http.ResponseWriter, r *http.Request) {
	raw := r.FormValue("role")
	role, ok := roleAllowlist[raw]
	if !ok {
		http.Error(w, "invalid role", http.StatusBadRequest)
		return
	}
	// ok: vygl.go.trustbound.securecookie-taint
	encoded, _ := sc.Encode("user_role", role)
	http.SetCookie(w, &http.Cookie{Name: "user_role", Value: encoded})
}

// Safe: numeric page validated through strconv
func setPageCookieSafe(w http.ResponseWriter, r *http.Request) {
	raw := r.FormValue("page")
	page, err := strconv.Atoi(raw)
	if err != nil || page < 1 {
		http.Error(w, "invalid page", http.StatusBadRequest)
		return
	}
	// ok: vygl.go.trustbound.securecookie-taint
	encoded, _ := sc.Encode("page", page)
	http.SetCookie(w, &http.Cookie{Name: "page", Value: encoded})
}

// Safe: server-derived user ID (not raw request data)
func loginCookieSafe(w http.ResponseWriter, serverDerivedUserID int64) {
	// ok: vygl.go.trustbound.securecookie-taint
	encoded, _ := sc.Encode("user_id", serverDerivedUserID)
	http.SetCookie(w, &http.Cookie{Name: "user_id", Value: encoded, HttpOnly: true, Secure: true})
}

// Safe: same-shaped FormValue method on a non-request defaults type
type cookieDefaults struct{}

func (f *cookieDefaults) FormValue(k string) string { return k }

func seedCookieDefaults(w http.ResponseWriter, f *cookieDefaults) {
	// ok: vygl.go.trustbound.securecookie-taint
	encoded, _ := sc.Encode("theme", f.FormValue("theme"))
	http.SetCookie(w, &http.Cookie{Name: "theme", Value: encoded})
}

// A two-argument Encode on an unrelated encoder is not a signed cookie.
type labelEncoder interface {
	Encode(kind string, value string) (string, error)
}

var labels labelEncoder

func renderLabel(w http.ResponseWriter, r *http.Request) {
	text := r.FormValue("text")
	// ok: vygl.go.trustbound.securecookie-taint
	out, _ := labels.Encode("qr", text)
	w.Write([]byte(out))
}
