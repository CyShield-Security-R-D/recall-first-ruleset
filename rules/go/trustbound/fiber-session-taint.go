package handlers

import (
	"net/http"
	"strconv"

	"github.com/gofiber/fiber/v2"
	fibersession "github.com/gofiber/fiber/v2/middleware/session"
)

var store = fibersession.New()

// Tainted: raw query param written directly to fiber session
func setRole(c *fiber.Ctx) error {
	sess, _ := store.Get(c)
	role := c.Query("role")
	// ruleid: vygl.go.trustbound.fiber-session-taint
	sess.Set("role", role)
	return sess.Save()
}

// Tainted: raw path param written to fiber session
func setLocale(c *fiber.Ctx) error {
	sess, _ := store.Get(c)
	locale := c.Params("locale")
	// ruleid: vygl.go.trustbound.fiber-session-taint
	sess.Set("locale", locale)
	return sess.Save()
}

// Tainted: raw form value written to fiber session
func setTheme(c *fiber.Ctx) error {
	sess, _ := store.Get(c)
	theme := c.FormValue("theme")
	// ruleid: vygl.go.trustbound.fiber-session-taint
	sess.Set("theme", theme)
	return sess.Save()
}

// Tainted: raw header written to fiber session
func setAgent(c *fiber.Ctx) error {
	sess, _ := store.Get(c)
	agent := c.Get("User-Agent")
	// ruleid: vygl.go.trustbound.fiber-session-taint
	sess.Set("agent", agent)
	return sess.Save()
}

var localeMap = map[string]string{
	"en": "en",
	"fr": "fr",
	"de": "de",
}

// Safe: validated via map lookup
func setLocaleSafe(c *fiber.Ctx) error {
	sess, _ := store.Get(c)
	raw := c.Query("locale")
	locale, ok := localeMap[raw]
	if !ok {
		return c.SendStatus(400)
	}
	// ok: vygl.go.trustbound.fiber-session-taint
	sess.Set("locale", locale)
	return sess.Save()
}

// Safe: numeric value validated through strconv
func setPageSafe(c *fiber.Ctx) error {
	sess, _ := store.Get(c)
	raw := c.Query("page")
	page, err := strconv.Atoi(raw)
	if err != nil || page < 1 {
		return c.SendStatus(400)
	}
	// ok: vygl.go.trustbound.fiber-session-taint
	sess.Set("page", page)
	return sess.Save()
}

// Safe: server-derived user ID (not raw request data)
func loginSafe(c *fiber.Ctx, serverDerivedUserID int64) error {
	sess, _ := store.Get(c)
	// ok: vygl.go.trustbound.fiber-session-taint
	sess.Set("user_id", serverDerivedUserID)
	return sess.Save()
}

// Safe: minio-style net/http handler -- NOT a fiber handler and not a fiber
// session. r.Header.Get reads a request header and w.Header().Set writes a
// response header; this is an HTTP header passthrough, not a session trust
// boundary, and must NOT fire.
func notFiberHeaderPassthrough(w http.ResponseWriter, r *http.Request) {
	algo := r.Header.Get("X-Amz-Server-Side-Encryption-Customer-Algorithm")
	// ok: vygl.go.trustbound.fiber-session-taint
	w.Header().Set("X-Amz-Server-Side-Encryption-Customer-Algorithm", algo)
}

// Safe: net/http handler writing request form data into a response header map.
// The map has a Set method but is not a fiber session store.
func notFiberFormPassthrough(w http.ResponseWriter, r *http.Request) {
	deployment := r.Form.Get("deployment-type")
	// ok: vygl.go.trustbound.fiber-session-taint
	w.Header().Set("X-Deployment-Type", deployment)
}
