package portal

import (
	"net/http"

	sessions "github.com/gorilla/sessions"
)

var loginStore = sessions.NewFilesystemStore("", []byte("placeholder"))

func embedWidgetSession(w http.ResponseWriter, r *http.Request) {
	state, _ := loginStore.Get(r, "widget")
	// ruleid: vygl.go.gorilla.session-cookie-samesite-none
	state.Options = &sessions.Options{
		Path: "/embed",
		Secure: true, SameSite: http.SameSiteNoneMode,
	}
	state.Save(r, w)
}

func init() {
	// ruleid: vygl.go.gorilla.session-cookie-samesite-none
	loginStore.Options = &sessions.Options{SameSite: http.SameSiteNoneMode, MaxAge: 900}
}

func dashboardSession(w http.ResponseWriter, r *http.Request) {
	state, _ := loginStore.Get(r, "dashboard")
	// ok: vygl.go.gorilla.session-cookie-samesite-none
	state.Options = &sessions.Options{Path: "/dash", Secure: true, SameSite: http.SameSiteLaxMode}
	state.Save(r, w)
}

func adminSession(w http.ResponseWriter, r *http.Request) {
	state, _ := loginStore.Get(r, "admin")
	// ok: vygl.go.gorilla.session-cookie-samesite-none
	state.Options = &sessions.Options{
		Path: "/admin",
		HttpOnly: true, SameSite: http.SameSiteStrictMode,
	}
	state.Save(r, w)
}

func legacySession() *sessions.Options {
	// ok: vygl.go.gorilla.session-cookie-samesite-none
	return &sessions.Options{Path: "/", MaxAge: 3600}
}
