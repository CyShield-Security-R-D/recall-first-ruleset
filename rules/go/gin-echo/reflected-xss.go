package handlers

import (
	"fmt"
	"html"
	"net/http"
	"strconv"

	"github.com/gin-gonic/gin"
	"github.com/labstack/echo/v4"
	"github.com/microcosm-cc/bluemonday"
)

func ginReflectName(c *gin.Context) {
	name := c.Query("name")
	// ruleid: vygl.go.gin-echo.reflected-xss
	c.String(http.StatusOK, "<h1>Hello %s</h1>", name)
}

func ginRawHTML(c *gin.Context) {
	body := c.Param("body")
	// ruleid: vygl.go.gin-echo.reflected-xss
	c.Data(http.StatusOK, "text/html", []byte(body))
}

func ginDefaultQuery(c *gin.Context) {
	q := c.DefaultQuery("q", "")
	// ruleid: vygl.go.gin-echo.reflected-xss
	c.String(http.StatusOK, "<p>%s</p>", q)
}

func ginPostForm(c *gin.Context) {
	comment := c.PostForm("comment")
	// ruleid: vygl.go.gin-echo.reflected-xss
	c.String(http.StatusOK, "<p>%s</p>", comment)
}

func ginHeader(c *gin.Context) {
	ua := c.GetHeader("User-Agent")
	// ruleid: vygl.go.gin-echo.reflected-xss
	c.String(http.StatusOK, "<p>%s</p>", ua)
}

func ginCookie(c *gin.Context) {
	tok, _ := c.Cookie("token")
	// ruleid: vygl.go.gin-echo.reflected-xss
	c.String(http.StatusOK, "<span>%s</span>", tok)
}

func echoReflectName(c echo.Context) error {
	name := c.QueryParam("name")
	// ruleid: vygl.go.gin-echo.reflected-xss
	return c.HTML(http.StatusOK, "<div>"+name+"</div>")
}

func echoFormValue(c echo.Context) error {
	comment := c.FormValue("comment")
	// ruleid: vygl.go.gin-echo.reflected-xss
	return c.HTML(http.StatusOK, "<p>"+comment+"</p>")
}

func echoParam(c echo.Context) error {
	id := c.Param("id")
	// ruleid: vygl.go.gin-echo.reflected-xss
	return c.HTML(http.StatusOK, "<span>"+id+"</span>")
}

func echoHTMLBlob(c echo.Context) error {
	q := c.QueryParam("q")
	// ruleid: vygl.go.gin-echo.reflected-xss
	return c.HTMLBlob(http.StatusOK, []byte("<b>"+q+"</b>"))
}

func echoHeader(c echo.Context) error {
	ua := c.Request().Header.Get("User-Agent")
	// ruleid: vygl.go.gin-echo.reflected-xss
	return c.HTML(http.StatusOK, "<p>"+ua+"</p>")
}

func ginReflectSafe(c *gin.Context) {
	name := c.Query("name")
	safe := html.EscapeString(name)
	// ok: vygl.go.gin-echo.reflected-xss
	c.String(http.StatusOK, "<h1>Hello %s</h1>", safe)
}

func ginPlainText(c *gin.Context) {
	name := c.Query("name")
	// ok: vygl.go.gin-echo.reflected-xss
	c.Data(http.StatusOK, "text/plain", []byte(name))
	_ = fmt.Sprintf
}

// Non-request receiver with a same-shaped Query method: not a gin/echo source.
type pageStore struct{}

func (s *pageStore) Query(k string) string { return k }

type consoleWriter struct{}

func (w consoleWriter) String(code int, format string, args ...interface{}) {}

func renderStoredPage(s *pageStore, w consoleWriter) {
	motd := s.Query("motd")
	// ok: vygl.go.gin-echo.reflected-xss
	w.String(200, "<p>%s</p>", motd)
}

// Sanitizer: numeric parse breaks the taint before the sink.
func ginReflectCount(c *gin.Context) {
	n, _ := strconv.Atoi(c.Query("count"))
	// ok: vygl.go.gin-echo.reflected-xss
	c.String(http.StatusOK, "<p>%s items</p>", strconv.Itoa(n))
}

// Sanitizer: bluemonday policy Sanitize.
func ginReflectSanitized(c *gin.Context) {
	p := bluemonday.UGCPolicy()
	safe := p.Sanitize(c.Query("bio"))
	// ok: vygl.go.gin-echo.reflected-xss
	c.String(http.StatusOK, "<div>%s</div>", safe)
}

// Sanitizer: bluemonday policy SanitizeBytes.
func ginReflectSanitizedBytes(c *gin.Context) {
	p := bluemonday.UGCPolicy()
	safe := p.SanitizeBytes([]byte(c.Query("bio")))
	// ok: vygl.go.gin-echo.reflected-xss
	c.Data(http.StatusOK, "text/html", safe)
}
