package handlers

import (
	"net/http"
	"strconv"

	"github.com/gin-gonic/gin"
	"github.com/labstack/echo/v4"
)

func ginFetch(c *gin.Context) {
	target := c.Query("url")
	// ruleid: vygl.go.gin-echo.ssrf
	resp, err := http.Get(target)
	if err != nil {
		return
	}
	defer resp.Body.Close()
}

func echoProxy(c echo.Context) error {
	target := c.QueryParam("u")
	// ruleid: vygl.go.gin-echo.ssrf
	req, _ := http.NewRequestWithContext(c.Request().Context(), "GET", target, nil)
	_, err := http.DefaultClient.Do(req)
	return err
}

var hostAllow = map[string]string{"weather": "https://api.weather.example/v1", "stock": "https://api.stock.example/v1"}

func ginFetchSafe(c *gin.Context) {
	key := c.Query("svc")
	base, ok := hostAllow[key]
	if !ok {
		c.Status(400)
		return
	}
	// ok: vygl.go.gin-echo.ssrf
	resp, err := http.Get(base)
	if err != nil {
		return
	}
	defer resp.Body.Close()
}

// Non-request receiver with a same-shaped Query method: not a gin/echo source.
type urlStore struct{}

func (s *urlStore) Query(k string) string { return k }

func fetchStored(s *urlStore) {
	target := s.Query("endpoint")
	// ok: vygl.go.gin-echo.ssrf
	resp, err := http.Get(target)
	if err != nil {
		return
	}
	defer resp.Body.Close()
}

// Sanitizer: numeric parse breaks the taint before the sink.
func ginFetchPage(c *gin.Context) {
	page, _ := strconv.Atoi(c.Query("page"))
	// ok: vygl.go.gin-echo.ssrf
	resp, err := http.Get("https://api.internal.example/items?page=" + strconv.Itoa(page))
	if err != nil {
		return
	}
	defer resp.Body.Close()
}
