package handlers

import (
	"crypto/tls"
	"fmt"
	"net"
	"net/http"
	"net/url"
	"strconv"
	"strings"

	"github.com/gofiber/fiber/v2"
)

func fetch(c *fiber.Ctx) error {
	target := c.Query("url")
	// ruleid: vygl.go.fiber.ssrf
	resp, err := http.Get(target)
	if err != nil {
		return err
	}
	defer resp.Body.Close()
	return nil
}

func webhook(c *fiber.Ctx) error {
	endpoint := c.FormValue("endpoint")
	// ruleid: vygl.go.fiber.ssrf
	req, err := http.NewRequest("POST", endpoint, nil)
	_ = req
	return err
}

func proxy(c *fiber.Ctx) error {
	host := c.Params("host")
	client := &http.Client{}
	// ruleid: vygl.go.fiber.ssrf
	resp, err := client.Get("https://" + host + "/status")
	_ = resp
	return err
}

func postFormSink(c *fiber.Ctx) error {
	target := c.Query("dst")
	// ruleid: vygl.go.fiber.ssrf
	resp, err := http.PostForm(target, url.Values{"k": {"v"}})
	_ = resp
	return err
}

func headSink(c *fiber.Ctx) error {
	target := c.Cookies("redirect_url")
	// ruleid: vygl.go.fiber.ssrf
	resp, err := http.Head(target)
	_ = resp
	return err
}

func defaultClientSink(c *fiber.Ctx) error {
	target := c.Get("X-Callback-URL")
	// ruleid: vygl.go.fiber.ssrf
	resp, err := http.DefaultClient.Get(target)
	_ = resp
	return err
}

func newRequestWithContextSink(c *fiber.Ctx) error {
	target := c.Params("svc")
	// ruleid: vygl.go.fiber.ssrf
	req, err := http.NewRequestWithContext(c.Context(), "GET", target, nil)
	if err != nil {
		return err
	}
	// ruleid: vygl.go.fiber.ssrf
	resp, err := http.DefaultClient.Do(req)
	_ = resp
	return err
}

func dialSink(c *fiber.Ctx) error {
	addr := c.Query("host")
	// ruleid: vygl.go.fiber.ssrf
	conn, err := net.Dial("tcp", addr)
	_ = conn
	return err
}

func tlsDialSink(c *fiber.Ctx) error {
	addr := c.Query("target")
	// ruleid: vygl.go.fiber.ssrf
	conn, err := tls.Dial("tcp", addr, nil)
	_ = conn
	return err
}

func fetchConstantURL() error {
	// ok: vygl.go.fiber.ssrf
	resp, err := http.Get("https://api.internal/status")
	if err != nil {
		return err
	}
	defer resp.Body.Close()
	return nil
}

func fetchPort(c *fiber.Ctx) error {
	port, _ := strconv.Atoi(c.Query("port"))
	// ok: vygl.go.fiber.ssrf
	conn, err := net.Dial("tcp", fmt.Sprintf("127.0.0.1:%d", port))
	_ = conn
	return err
}

// Same-shaped method call on a non-request value: must NOT be a taint source.
type urlStore struct{}

func (s *urlStore) Query(k string) string { return k }

func drainURLs(s *urlStore) error {
	endpoint := s.Query("endpoint")
	// ok: vygl.go.fiber.ssrf
	resp, err := http.Get(endpoint)
	_ = resp
	return err
}

// The destination is checked by a URL validator and the request is rejected on failure.
func validateOutboundURL(raw string) error { return nil }

func fetchValidated(c *fiber.Ctx) error {
	target := c.Query("url")
	if err := validateOutboundURL(target); err != nil {
		return nil
	}
	// ok: vygl.go.fiber.ssrf
	resp, err := http.Get(target)
	if err == nil {
		resp.Body.Close()
	}
	return nil
}

// A validator whose verdict is ignored does not stop the flow.
func fetchValidatedIgnored(c *fiber.Ctx) error {
	target := c.Query("url")
	_ = validateOutboundURL(target)
	// ruleid: vygl.go.fiber.ssrf
	resp, err := http.Get(target)
	if err == nil {
		resp.Body.Close()
	}
	return nil
}

// Request data is only the BODY of a POST to a fixed endpoint: the destination is not attacker-controlled.
func notify(c *fiber.Ctx) error {
	payload := c.FormValue("msg")
	// ok: vygl.go.fiber.ssrf
	resp, err := http.Post("https://hooks.internal.example/notify", "text/plain", strings.NewReader(payload))
	if err == nil {
		resp.Body.Close()
	}
	return err
}

// A destination allow-list helper used as a negated guard rejects before the request.
func isAllowedHost(raw string) bool { return false }

func fetchAllowedHost(c *fiber.Ctx) error {
	target := c.Query("url")
	if !isAllowedHost(target) {
		return fiber.ErrForbidden
	}
	// ok: vygl.go.fiber.ssrf
	resp, err := http.Get(target)
	if err == nil {
		resp.Body.Close()
	}
	return nil
}

// A syntax-only check says nothing about WHERE the request goes: still SSRF.
func isValidURL(raw string) bool { return raw != "" }

func fetchSyntaxChecked(c *fiber.Ctx) error {
	target := c.Query("url")
	if !isValidURL(target) {
		return fiber.ErrBadRequest
	}
	// ruleid: vygl.go.fiber.ssrf
	resp, err := http.Get(target)
	if err == nil {
		resp.Body.Close()
	}
	return nil
}
