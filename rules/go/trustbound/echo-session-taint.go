package handlers

import (
	"net/http"
	"strconv"

	"github.com/labstack/echo/v4"
	"github.com/gorilla/sessions"
)

var store = sessions.NewCookieStore([]byte("secret"))

// Tainted: raw query param written to echo session via gorilla Values map
func setRole(c echo.Context) error {
	sess, _ := store.Get(c.Request(), "session")
	role := c.QueryParam("role")
	// ruleid: vygl.go.trustbound.echo-session-taint
	sess.Values["role"] = role
	return sess.Save(c.Request(), c.Response())
}

// Tainted: raw form value written to echo session
func setLocale(c echo.Context) error {
	sess, _ := store.Get(c.Request(), "session")
	locale := c.FormValue("locale")
	// ruleid: vygl.go.trustbound.echo-session-taint
	sess.Values["locale"] = locale
	return sess.Save(c.Request(), c.Response())
}

// Tainted: raw path param written to echo session
func setTheme(c echo.Context) error {
	sess, _ := store.Get(c.Request(), "session")
	theme := c.Param("theme")
	// ruleid: vygl.go.trustbound.echo-session-taint
	sess.Values["theme"] = theme
	return sess.Save(c.Request(), c.Response())
}

// Tainted: raw header written to echo session
func setVersion(c echo.Context) error {
	sess, _ := store.Get(c.Request(), "session")
	v := c.Request().Header.Get("X-App-Version")
	// ruleid: vygl.go.trustbound.echo-session-taint
	sess.Values["version"] = v
	return sess.Save(c.Request(), c.Response())
}

// Tainted: raw cookie written to echo session
func setCookieVal(c echo.Context) error {
	sess, _ := store.Get(c.Request(), "session")
	ck, _ := c.Cookie("prefs")
	// ruleid: vygl.go.trustbound.echo-session-taint
	sess.Values["prefs"] = ck.Value
	return sess.Save(c.Request(), c.Response())
}

var localeMap = map[string]string{
	"en": "en",
	"fr": "fr",
}

// Safe: validated via allowlist map lookup
func setLocaleSafe(c echo.Context) error {
	sess, _ := store.Get(c.Request(), "session")
	raw := c.QueryParam("locale")
	locale, ok := localeMap[raw]
	if !ok {
		return c.String(http.StatusBadRequest, "invalid locale")
	}
	// ok: vygl.go.trustbound.echo-session-taint
	sess.Values["locale"] = locale
	return sess.Save(c.Request(), c.Response())
}

// Safe: numeric value validated through strconv
func setPageSafe(c echo.Context) error {
	sess, _ := store.Get(c.Request(), "session")
	raw := c.QueryParam("page")
	page, err := strconv.Atoi(raw)
	if err != nil || page < 1 {
		return c.String(http.StatusBadRequest, "invalid page")
	}
	// ok: vygl.go.trustbound.echo-session-taint
	sess.Values["page"] = page
	return sess.Save(c.Request(), c.Response())
}

// Safe: server-derived user ID from DB lookup
func loginSafe(c echo.Context, serverDerivedUserID int64) error {
	sess, _ := store.Get(c.Request(), "session")
	// ok: vygl.go.trustbound.echo-session-taint
	sess.Values["user_id"] = serverDerivedUserID
	return sess.Save(c.Request(), c.Response())
}

// Safe: same-shaped QueryParam method on a non-echo config type — not request data
type configSource struct{}

func (s *configSource) QueryParam(k string) string { return k }

func seedSessionDefaults(s *configSource, r *http.Request, w http.ResponseWriter) {
	sess, _ := store.Get(r, "session")
	v := s.QueryParam("locale")
	// ok: vygl.go.trustbound.echo-session-taint
	sess.Values["locale"] = v
	return
}
