package handlers

import (
	"net/http"
	"strconv"

	"github.com/gorilla/sessions"
)

var store = sessions.NewCookieStore([]byte("secret"))

// Tainted: raw query param written directly to session.Values
func loginHandler(w http.ResponseWriter, r *http.Request) {
	sess, _ := store.Get(r, "session")
	role := r.FormValue("role")
	// ruleid: vygl.go.trustbound.gorilla-session-taint
	sess.Values["role"] = role
	sess.Save(r, w)
}

// Tainted: raw header written to session.Values
func setLocale(w http.ResponseWriter, r *http.Request) {
	sess, _ := store.Get(r, "session")
	locale := r.Header.Get("X-Locale")
	// ruleid: vygl.go.trustbound.gorilla-session-taint
	sess.Values["locale"] = locale
	sess.Save(r, w)
}

// Tainted: path value written to session.Values
func setTheme(w http.ResponseWriter, r *http.Request) {
	sess, _ := store.Get(r, "session")
	theme := r.URL.Query().Get("theme")
	// ruleid: vygl.go.trustbound.gorilla-session-taint
	sess.Values["theme"] = theme
	sess.Save(r, w)
}

// Tainted: raw query param written via AddFlash
func flashMessage(w http.ResponseWriter, r *http.Request) {
	sess, _ := store.Get(r, "session")
	msg := r.FormValue("msg")
	// ruleid: vygl.go.trustbound.gorilla-session-taint
	sess.AddFlash(msg)
	sess.Save(r, w)
}

var roleAllowlist = map[string]string{
	"admin":  "admin",
	"user":   "user",
	"viewer": "viewer",
}

// Safe: validated role from server-side map lookup; stored value is map-derived constant
func loginHandlerSafe(w http.ResponseWriter, r *http.Request) {
	sess, _ := store.Get(r, "session")
	raw := r.FormValue("role")
	role, ok := roleAllowlist[raw]
	if !ok {
		http.Error(w, "invalid role", http.StatusBadRequest)
		return
	}
	// ok: vygl.go.trustbound.gorilla-session-taint
	sess.Values["role"] = role
	sess.Save(r, w)
}

// Safe: numeric value parsed through strconv before storing
func setPageSafe(w http.ResponseWriter, r *http.Request) {
	sess, _ := store.Get(r, "session")
	raw := r.FormValue("page")
	page, err := strconv.Atoi(raw)
	if err != nil || page < 1 {
		http.Error(w, "invalid page", http.StatusBadRequest)
		return
	}
	// ok: vygl.go.trustbound.gorilla-session-taint
	sess.Values["page"] = page
	sess.Save(r, w)
}

// Safe: server-derived user ID from DB lookup (not the raw request value)
func loginWithDBSafe(w http.ResponseWriter, r *http.Request, dbUserID int64) {
	sess, _ := store.Get(r, "session")
	// ok: vygl.go.trustbound.gorilla-session-taint
	sess.Values["user_id"] = dbUserID
	sess.Save(r, w)
}

// Safe: same-shaped FormValue method on a non-request defaults type
type defaultsForm struct{}

func (f *defaultsForm) FormValue(k string) string { return k }

func seedSessionDefaults(f *defaultsForm, sess *sessions.Session) {
	// ok: vygl.go.trustbound.gorilla-session-taint
	sess.Values["theme"] = f.FormValue("theme")
}
