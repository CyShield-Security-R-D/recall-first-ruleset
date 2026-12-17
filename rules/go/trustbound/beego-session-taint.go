package controllers

import (
	"strconv"

	"github.com/beego/beego/v2/server/web"
)

type UserController struct {
	web.Controller
}

// Tainted: raw string input written to beego session
func (c *UserController) SetRole() {
	role := c.GetString("role")
	// ruleid: vygl.go.trustbound.beego-session-taint
	c.SetSession("role", role)
}

// Tainted: raw query input written to beego session
func (c *UserController) SetLocale() {
	locale := c.Input().Query("locale")
	// ruleid: vygl.go.trustbound.beego-session-taint
	c.SetSession("locale", locale)
}

// Tainted: raw path param written to beego session
func (c *UserController) SetPage() {
	page := c.Ctx.Input.Param(":page")
	// ruleid: vygl.go.trustbound.beego-session-taint
	c.SetSession("current_page", page)
}

// Tainted: raw header written to beego session
func (c *UserController) SetVersion() {
	v := c.Ctx.Request.Header.Get("X-App-Version")
	// ruleid: vygl.go.trustbound.beego-session-taint
	c.SetSession("app_version", v)
}

var roleMap = map[string]string{
	"admin":  "admin",
	"user":   "user",
	"viewer": "viewer",
}

// Safe: validated via allowlist map lookup
func (c *UserController) SetRoleSafe() {
	raw := c.GetString("role")
	role, ok := roleMap[raw]
	if !ok {
		c.Abort("400")
		return
	}
	// ok: vygl.go.trustbound.beego-session-taint
	c.SetSession("role", role)
}

// Safe: numeric value validated through strconv
func (c *UserController) SetPageSafe() {
	raw := c.GetString("page")
	page, err := strconv.Atoi(raw)
	if err != nil || page < 1 {
		c.Abort("400")
		return
	}
	// ok: vygl.go.trustbound.beego-session-taint
	c.SetSession("current_page", page)
}

// Safe: server-derived user ID from DB lookup
func (c *UserController) LoginSafe(serverDerivedUserID int64) {
	// ok: vygl.go.trustbound.beego-session-taint
	c.SetSession("user_id", serverDerivedUserID)
}

// Safe: GetString on a non-Controller settings type — not beego request input
type settingsStore struct{}

func (s *settingsStore) GetString(k string) string { return k }

func seedSessionDefaults(s *settingsStore, c *UserController) {
	v := s.GetString("default_role")
	// ok: vygl.go.trustbound.beego-session-taint
	c.SetSession("role", v)
}
