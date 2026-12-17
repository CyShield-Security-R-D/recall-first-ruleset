package controllers

import (
	"fmt"
	"html"
	"io"
	"strconv"

	beego "github.com/beego/beego/v2/server/web"
	"github.com/microcosm-cc/bluemonday"
)

type MainController struct {
	beego.Controller
}

func (c *MainController) Greet() {
	name := c.GetString("name")
	c.Ctx.ResponseWriter.Header().Set("Content-Type", "text/html")
	// ruleid: vygl.go.beego.reflected-xss
	c.Ctx.WriteString("<h1>Hello " + name + "</h1>")
}

func (c *MainController) Echo() {
	msg := c.GetString("msg")
	c.Ctx.ResponseWriter.Header().Set("Content-Type", "text/html")
	// ruleid: vygl.go.beego.reflected-xss
	c.Ctx.ResponseWriter.Write([]byte("<p>" + msg + "</p>"))
}

func (c *MainController) Banner() {
	ua := c.Ctx.Request.Header.Get("User-Agent")
	c.Ctx.ResponseWriter.Header().Set("Content-Type", "text/html")
	// ruleid: vygl.go.beego.reflected-xss
	io.WriteString(c.Ctx.ResponseWriter, "<span>"+ua+"</span>")
}

func (c *MainController) Search() {
	q := c.Ctx.Input.Query("q")
	c.Ctx.ResponseWriter.Header().Set("Content-Type", "text/html")
	// ruleid: vygl.go.beego.reflected-xss
	fmt.Fprintf(c.Ctx.ResponseWriter, "<b>%s</b>", q)
}

func (c *MainController) Profile() {
	bio := c.Ctx.Request.FormValue("bio")
	c.Ctx.ResponseWriter.Header().Set("Content-Type", "text/html")
	// ruleid: vygl.go.beego.reflected-xss
	c.Ctx.WriteString("<div>" + bio + "</div>")
}

func (c *MainController) GreetSafe() {
	name := c.GetString("name")
	safe := html.EscapeString(name)
	c.Ctx.ResponseWriter.Header().Set("Content-Type", "text/html")
	// ok: vygl.go.beego.reflected-xss
	c.Ctx.WriteString("<h1>Hello " + safe + "</h1>")
}

func (c *MainController) Static() {
	// ok: vygl.go.beego.reflected-xss
	c.Ctx.WriteString("<p>static content</p>")
}

// Safe: request value is sanitized to an integer before hitting the response.
func (c *MainController) ShowCount() {
	count, err := strconv.Atoi(c.GetString("count"))
	if err != nil {
		count = 0
	}
	c.Ctx.ResponseWriter.Header().Set("Content-Type", "text/html")
	// ok: vygl.go.beego.reflected-xss
	c.Ctx.WriteString("<p>count: " + strconv.Itoa(count) + "</p>")
}

// Safe: request value passes through a bluemonday policy before the response.
func (c *MainController) Comment() {
	comment := c.GetString("comment")
	p := bluemonday.UGCPolicy()
	c.Ctx.ResponseWriter.Header().Set("Content-Type", "text/html")
	// ok: vygl.go.beego.reflected-xss
	c.Ctx.WriteString("<div>" + p.Sanitize(comment) + "</div>")
}

// Safe: bluemonday SanitizeBytes before writing raw bytes.
func (c *MainController) CommentBytes() {
	comment := c.GetString("comment")
	p := bluemonday.UGCPolicy()
	c.Ctx.ResponseWriter.Header().Set("Content-Type", "text/html")
	// ok: vygl.go.beego.reflected-xss
	c.Ctx.ResponseWriter.Write(p.SanitizeBytes([]byte(comment)))
}

// Safe: GetString on a viper-like config struct, not a Beego controller —
// the banner is operator-controlled, not request data.
type siteConfig struct {
	banner string
}

func (s *siteConfig) GetString(key string) string { return s.banner }

var cfg = &siteConfig{banner: "<b>welcome</b>"}

func (c *MainController) Footer() {
	footer := cfg.GetString("footer")
	c.Ctx.ResponseWriter.Header().Set("Content-Type", "text/html")
	// ok: vygl.go.beego.reflected-xss
	c.Ctx.WriteString("<div>" + footer + "</div>")
}
