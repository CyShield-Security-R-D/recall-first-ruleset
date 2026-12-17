package handlers

import (
	"net/http"
	"strconv"
	"strings"

	"github.com/gin-gonic/gin"
	"github.com/labstack/echo/v4"
)

func ginRedirect(c *gin.Context) {
	target := c.Query("next")
	// ruleid: vygl.go.gin-echo.open-redirect
	c.Redirect(http.StatusFound, target)
}

func echoRedirectHeader(c echo.Context) error {
	target := c.QueryParam("url")
	// ruleid: vygl.go.gin-echo.open-redirect
	c.Response().Header().Set("Location", target)
	return nil
}

var allowed = map[string]string{"home": "/dashboard", "settings": "/settings"}

func ginRedirectSafe(c *gin.Context) {
	key := c.Query("next")
	dest, ok := allowed[key]
	if !ok {
		dest = "/"
	}
	// ok: vygl.go.gin-echo.open-redirect
	c.Redirect(http.StatusFound, dest)
}

func ginRedirectRelative(c *gin.Context) {
	target := c.Query("next")
	if !strings.HasPrefix(target, "/") || strings.HasPrefix(target, "//") {
		target = "/"
	}
	// ok: vygl.go.gin-echo.open-redirect
	c.Redirect(http.StatusFound, "/")
	_ = target
}

// Non-request receiver with a same-shaped Query method: not a gin/echo source.
type routeStore struct{}

func (s *routeStore) Query(k string) string { return k }

func redirectStored(w http.ResponseWriter, s *routeStore) {
	target := s.Query("route")
	// ok: vygl.go.gin-echo.open-redirect
	w.Header().Set("Location", target)
}

// Sanitizer: numeric parse breaks the taint before the sink.
func ginRedirectPage(c *gin.Context) {
	page, _ := strconv.Atoi(c.Query("page"))
	// ok: vygl.go.gin-echo.open-redirect
	c.Redirect(http.StatusFound, "/list?page="+strconv.Itoa(page))
}
