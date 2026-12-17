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
