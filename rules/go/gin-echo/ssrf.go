package handlers

import (
	"net/http"
	"strconv"
	"strings"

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

// The destination is checked by a URL validator and the request is rejected on failure.
func validateOutboundURL(raw string) error { return nil }

func fetchValidated(c *gin.Context)  {
	target := c.Query("url")
	if err := validateOutboundURL(target); err != nil {
		return 
	}
	// ok: vygl.go.gin-echo.ssrf
	resp, err := http.Get(target)
	if err == nil {
		resp.Body.Close()
	}
	return 
}

// A validator whose verdict is ignored does not stop the flow.
func fetchValidatedIgnored(c *gin.Context)  {
	target := c.Query("url")
	_ = validateOutboundURL(target)
	// ruleid: vygl.go.gin-echo.ssrf
	resp, err := http.Get(target)
	if err == nil {
		resp.Body.Close()
	}
	return 
}

// Request data is only the BODY of a POST to a fixed endpoint: the destination is not attacker-controlled.
func ginNotify(c *gin.Context)  {
	payload := c.PostForm("msg")
	// ok: vygl.go.gin-echo.ssrf
	resp, err := http.Post("https://hooks.internal.example/notify", "text/plain", strings.NewReader(payload))
	if err == nil {
		resp.Body.Close()
	}
	return 
}

// A destination allow-list helper used as a negated guard rejects before the request.
func isAllowedHost(raw string) bool { return false }

func fetchAllowedHost(c *gin.Context) {
	target := c.Query("url")
	if !isAllowedHost(target) {
		c.Status(http.StatusForbidden)
		return
	}
	// ok: vygl.go.gin-echo.ssrf
	resp, err := http.Get(target)
	if err == nil {
		resp.Body.Close()
	}
}

// A syntax-only check says nothing about WHERE the request goes: still SSRF.
func isValidURL(raw string) bool { return raw != "" }

func fetchSyntaxChecked(c *gin.Context) {
	target := c.Query("url")
	if !isValidURL(target) {
		c.Status(http.StatusBadRequest)
		return
	}
	// ruleid: vygl.go.gin-echo.ssrf
	resp, err := http.Get(target)
	if err == nil {
		resp.Body.Close()
	}
}
