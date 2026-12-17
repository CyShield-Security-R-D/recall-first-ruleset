package handlers

import (
	"context"
	"net/http"
	"strconv"

	"github.com/alexedwards/scs/v2"
)

var sessionManager = scs.New()

// Tainted: raw form value written to scs session
func setRoleHandler(w http.ResponseWriter, r *http.Request) {
	role := r.FormValue("role")
	// ruleid: vygl.go.trustbound.scs-session-taint
	sessionManager.Put(r.Context(), "role", role)
	w.WriteHeader(http.StatusOK)
}

// Tainted: raw query param written to scs session
func setLocaleHandler(w http.ResponseWriter, r *http.Request) {
	locale := r.URL.Query().Get("locale")
	// ruleid: vygl.go.trustbound.scs-session-taint
	sessionManager.Put(r.Context(), "locale", locale)
	w.WriteHeader(http.StatusOK)
}

// Tainted: raw header written to scs session
func setVersionHandler(w http.ResponseWriter, r *http.Request) {
	v := r.Header.Get("X-App-Version")
	// ruleid: vygl.go.trustbound.scs-session-taint
	sessionManager.Put(r.Context(), "app_version", v)
	w.WriteHeader(http.StatusOK)
}

// Tainted: cookie value written to scs session
func setCookieHandler(w http.ResponseWriter, r *http.Request) {
	c, _ := r.Cookie("prefs")
	// ruleid: vygl.go.trustbound.scs-session-taint
	sessionManager.Put(r.Context(), "prefs", c.Value)
	w.WriteHeader(http.StatusOK)
}

var themeMap = map[string]string{
	"dark":  "dark",
	"light": "light",
}

// Safe: validated via allowlist map lookup
func setThemeSafe(w http.ResponseWriter, r *http.Request) {
	raw := r.FormValue("theme")
	theme, ok := themeMap[raw]
	if !ok {
		http.Error(w, "invalid theme", http.StatusBadRequest)
		return
	}
	// ok: vygl.go.trustbound.scs-session-taint
	sessionManager.Put(r.Context(), "theme", theme)
}

// Safe: numeric value validated through strconv
func setPageSafe(w http.ResponseWriter, r *http.Request) {
	raw := r.FormValue("page")
	page, err := strconv.Atoi(raw)
	if err != nil || page < 1 {
		http.Error(w, "invalid page", http.StatusBadRequest)
		return
	}
	// ok: vygl.go.trustbound.scs-session-taint
	sessionManager.Put(r.Context(), "page", page)
}

// Safe: server-derived user ID (not raw request data)
func loginSafe(w http.ResponseWriter, r *http.Request, serverDerivedUserID int64) {
	// ok: vygl.go.trustbound.scs-session-taint
	sessionManager.Put(r.Context(), "user_id", serverDerivedUserID)
}

// Safe: same-shaped FormValue method on a non-request defaults type
type defaultsSource struct{}

func (f *defaultsSource) FormValue(k string) string { return k }

func seedSessionDefaults(ctx context.Context, f *defaultsSource) {
	// ok: vygl.go.trustbound.scs-session-taint
	sessionManager.Put(ctx, "theme", f.FormValue("theme"))
}

// A key-value store with the same Put(ctx, key, value) shape is not a session.
type objectStore interface {
	Put(ctx context.Context, key string, value any)
}

var uploads objectStore

func storeUploadNote(w http.ResponseWriter, r *http.Request) {
	note := r.FormValue("note")
	// ok: vygl.go.trustbound.scs-session-taint
	uploads.Put(r.Context(), "note", note)
	w.WriteHeader(http.StatusOK)
}
