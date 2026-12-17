package handlers

import (
	"html"
	"html/template"
	"net/http"
	"strconv"

	"github.com/gin-gonic/gin"
	"github.com/labstack/echo/v4"
	"github.com/microcosm-cc/bluemonday"
)

func ginRawHTMLType(c *gin.Context) {
	bio := c.PostForm("bio")
	// ruleid: vygl.go.gin-echo.template-html-bypass
	c.HTML(http.StatusOK, "profile.tmpl", gin.H{"Bio": template.HTML(bio)})
}

func ginRawJSType(c *gin.Context) {
	cfg := c.Query("cfg")
	// ruleid: vygl.go.gin-echo.template-html-bypass
	c.HTML(http.StatusOK, "page.tmpl", gin.H{"Config": template.JS(cfg)})
}

func ginRawJSStr(c *gin.Context) {
	cfg := c.GetHeader("X-Config")
	// ruleid: vygl.go.gin-echo.template-html-bypass
	_ = template.JSStr(cfg)
}

func ginRawSrcset(c *gin.Context) {
	imgs := c.Query("imgs")
	// ruleid: vygl.go.gin-echo.template-html-bypass
	_ = template.Srcset(imgs)
}

func ginRawURL(c *gin.Context) {
	next := c.Query("next")
	// ruleid: vygl.go.gin-echo.template-html-bypass
	_ = template.URL(next)
}

func ginRawCSS(c *gin.Context) {
	color := c.Param("color")
	// ruleid: vygl.go.gin-echo.template-html-bypass
	_ = template.CSS(color)
}

func ginRawHTMLAttr(c *gin.Context) {
	attr := c.Query("attr")
	// ruleid: vygl.go.gin-echo.template-html-bypass
	_ = template.HTMLAttr(attr)
}

func echoRawHTML(c echo.Context) error {
	bio := c.FormValue("bio")
	// ruleid: vygl.go.gin-echo.template-html-bypass
	_ = template.HTML(bio)
	return nil
}

func echoRawJS(c echo.Context) error {
	cfg := c.QueryParam("cfg")
	// ruleid: vygl.go.gin-echo.template-html-bypass
	_ = template.JS(cfg)
	return nil
}

func ginEscapedType(c *gin.Context) {
	bio := c.PostForm("bio")
	// ok: vygl.go.gin-echo.template-html-bypass
	c.HTML(http.StatusOK, "profile.tmpl", gin.H{"Bio": bio})
}

// Non-request receiver with a same-shaped Query method: not a gin/echo source.
type snippetStore struct{}

func (s *snippetStore) Query(k string) string { return k }

func renderStoredSnippet(s *snippetStore) template.HTML {
	snippet := s.Query("snippet")
	// ok: vygl.go.gin-echo.template-html-bypass
	return template.HTML(snippet)
}

// Sanitizer: numeric parse breaks the taint before the sink.
func ginCountBadge(c *gin.Context) {
	n, _ := strconv.Atoi(c.Query("count"))
	// ok: vygl.go.gin-echo.template-html-bypass
	_ = template.HTML("<b>" + strconv.Itoa(n) + "</b>")
}

// Sanitizer: html.EscapeString neutralizes markup.
func ginEscapedBio(c *gin.Context) {
	bio := html.EscapeString(c.PostForm("bio"))
	// ok: vygl.go.gin-echo.template-html-bypass
	_ = template.HTML("<p>" + bio + "</p>")
}

// Sanitizer: template.HTMLEscapeString neutralizes markup.
func ginTemplateEscapedBio(c *gin.Context) {
	bio := template.HTMLEscapeString(c.PostForm("bio"))
	// ok: vygl.go.gin-echo.template-html-bypass
	_ = template.HTML("<p>" + bio + "</p>")
}

// Sanitizer: bluemonday policy Sanitize.
func ginSanitizedBio(c *gin.Context) {
	p := bluemonday.UGCPolicy()
	bio := p.Sanitize(c.PostForm("bio"))
	// ok: vygl.go.gin-echo.template-html-bypass
	_ = template.HTML(bio)
}
