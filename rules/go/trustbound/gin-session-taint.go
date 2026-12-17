package handlers

import (
	"net/http"
	"strconv"

	ginsessions "github.com/gin-contrib/sessions"
	"github.com/gin-gonic/gin"
)

// Tainted: raw query param written directly into gin session
func setUserRole(c *gin.Context) {
	sess := ginsessions.Default(c)
	role := c.Query("role")
	// ruleid: vygl.go.trustbound.gin-session-taint
	sess.Set("role", role)
	sess.Save()
}

// Tainted: raw path param written into gin session
func setLocale(c *gin.Context) {
	sess := ginsessions.Default(c)
	locale := c.Param("locale")
	// ruleid: vygl.go.trustbound.gin-session-taint
	sess.Set("locale", locale)
	sess.Save()
}

// Tainted: raw POST form value written into gin session
func setPreference(c *gin.Context) {
	sess := ginsessions.Default(c)
	theme := c.PostForm("theme")
	// ruleid: vygl.go.trustbound.gin-session-taint
	sess.Set("theme", theme)
	sess.Save()
}

// Tainted: raw header value written into gin session
func setVersion(c *gin.Context) {
	sess := ginsessions.Default(c)
	v := c.GetHeader("X-App-Version")
	// ruleid: vygl.go.trustbound.gin-session-taint
	sess.Set("version", v)
	sess.Save()
}

var themeMap = map[string]string{
	"dark":  "dark",
	"light": "light",
}

// Safe: validated via map lookup (server-derived value stored, not raw request data)
func setPreferenceSafe(c *gin.Context) {
	sess := ginsessions.Default(c)
	raw := c.PostForm("theme")
	theme, ok := themeMap[raw]
	if !ok {
		c.JSON(http.StatusBadRequest, gin.H{"error": "invalid theme"})
		return
	}
	// ok: vygl.go.trustbound.gin-session-taint
	sess.Set("theme", theme)
	sess.Save()
}

// Safe: numeric value validated through strconv
func setPageSafe(c *gin.Context) {
	sess := ginsessions.Default(c)
	raw := c.Query("page")
	page, err := strconv.Atoi(raw)
	if err != nil || page < 1 {
		c.JSON(http.StatusBadRequest, gin.H{"error": "invalid page"})
		return
	}
	// ok: vygl.go.trustbound.gin-session-taint
	sess.Set("page", page)
	sess.Save()
}

// Safe: server-derived user ID from authentication (not the raw request field)
func loginSafe(c *gin.Context, serverDerivedUserID int64) {
	sess := ginsessions.Default(c)
	// ok: vygl.go.trustbound.gin-session-taint
	sess.Set("user_id", serverDerivedUserID)
	sess.Save()
}

// Safe: same-shaped Query method on a non-gin store type — not request data
type prefStore struct{}

func (s *prefStore) Query(k string) string { return k }

func seedSessionDefaults(s *prefStore, sess ginsessions.Session) {
	v := s.Query("default_theme")
	// ok: vygl.go.trustbound.gin-session-taint
	sess.Set("theme", v)
	sess.Save()
}

// Safe: c.Set is gin's request-scoped context store, not the session.
func requestIDMiddleware(c *gin.Context) {
	id := c.GetHeader("X-Request-ID")
	// ok: vygl.go.trustbound.gin-session-taint
	c.Set("requestID", id)
	c.Next()
}

// Safe: a cache with a Set method is not a session either.
type kvCache interface{ Set(k string, v any) }

func rememberQuery(c *gin.Context, cache kvCache) {
	q := c.Query("q")
	// ok: vygl.go.trustbound.gin-session-taint
	cache.Set("last_query", q)
}

// Tainted: session obtained inline, no local variable.
func setLangInline(c *gin.Context) {
	// ruleid: vygl.go.trustbound.gin-session-taint
	ginsessions.Default(c).Set("lang", c.Query("lang"))
}

// Tainted: session handle held by the handler struct.
type tenantHandler struct{ session ginsessions.Session }

func (h *tenantHandler) setTenant(c *gin.Context) {
	// ruleid: vygl.go.trustbound.gin-session-taint
	h.session.Set("tenant", c.Param("tenant"))
}

// Tainted: handle returned by a local helper under a one-letter name, then saved.
func currentSession(c *gin.Context) ginsessions.Session { return ginsessions.Default(c) }

func setRoleViaHelper(c *gin.Context) {
	s := currentSession(c)
	// ruleid: vygl.go.trustbound.gin-session-taint
	s.Set("role", c.Query("role"))
	_ = s.Save()
}

// Tainted: named session obtained with DefaultMany.
func setAdminFlag(c *gin.Context) {
	// ruleid: vygl.go.trustbound.gin-session-taint
	ginsessions.DefaultMany(c, "admin").Set("flag", c.PostForm("flag"))
}

// Safe: response header writes are not session writes.
func echoHeader(c *gin.Context) {
	// ok: vygl.go.trustbound.gin-session-taint
	c.Writer.Header().Set("X-Echo", c.Query("e"))
}
