package handlers

import (
	"fmt"
	"html"
	"strconv"

	"github.com/gofiber/fiber/v2"
	"github.com/microcosm-cc/bluemonday"
)

func greet(c *fiber.Ctx) error {
	name := c.Query("name")
	c.Type("html")
	// ruleid: vygl.go.fiber.reflected-xss
	return c.SendString("<h1>Hello " + name + "</h1>")
}

func echoBody(c *fiber.Ctx) error {
	body := c.Body()
	c.Set("Content-Type", "text/html")
	// ruleid: vygl.go.fiber.reflected-xss
	return c.Send(body)
}

func searchResult(c *fiber.Ctx) error {
	q := c.Params("q")
	c.Type("html")
	// ruleid: vygl.go.fiber.reflected-xss
	return c.WriteString("<p>Results for " + q + "</p>")
}

func headerReflect(c *fiber.Ctx) error {
	ua := c.Get("User-Agent")
	c.Type("html")
	// ruleid: vygl.go.fiber.reflected-xss
	return c.SendString("<p>" + ua + "</p>")
}

func cookieReflect(c *fiber.Ctx) error {
	sess := c.Cookies("session")
	c.Type("html")
	// ruleid: vygl.go.fiber.reflected-xss
	return c.SendString("<p>" + sess + "</p>")
}

func fmtReflect(c *fiber.Ctx) error {
	name := c.Query("name")
	c.Type("html")
	// ruleid: vygl.go.fiber.reflected-xss
	_, _ = fmt.Fprintf(c, "<b>%s</b>", name)
	return nil
}

func writeStringReflect(c *fiber.Ctx) error {
	q := c.Query("q")
	c.Type("html")
	// ruleid: vygl.go.fiber.reflected-xss
	return c.WriteString("<span>" + q + "</span>")
}

func greetSafe(c *fiber.Ctx) error {
	name := c.Query("name")
	c.Type("html")
	// ok: vygl.go.fiber.reflected-xss
	return c.SendString("<h1>Hello " + html.EscapeString(name) + "</h1>")
}

func plainText(c *fiber.Ctx) error {
	// ok: vygl.go.fiber.reflected-xss
	return c.SendString("static content")
}

func showCount(c *fiber.Ctx) error {
	n, _ := strconv.Atoi(c.Query("n"))
	c.Type("html")
	// ok: vygl.go.fiber.reflected-xss
	return c.SendString("<p>count: " + strconv.Itoa(n) + "</p>")
}

var ugcPolicy = bluemonday.UGCPolicy()

func showComment(c *fiber.Ctx) error {
	comment := c.Query("comment")
	c.Type("html")
	// ok: vygl.go.fiber.reflected-xss
	return c.SendString(ugcPolicy.Sanitize(comment))
}

// Same-shaped method calls on non-request values: must NOT be a taint source.
type msgStore struct{}

func (s *msgStore) Get(k string) string { return k }

type termWriter struct{}

func (t *termWriter) SendString(s string) error { return nil }

func drainMsgs(s *msgStore, t *termWriter) error {
	motd := s.Get("motd")
	// ok: vygl.go.fiber.reflected-xss
	return t.SendString("<p>" + motd + "</p>")
}
