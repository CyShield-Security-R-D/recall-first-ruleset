package handlers

import (
	"fmt"
	"strconv"

	"github.com/gofiber/fiber/v2"
)

func redirectNext(c *fiber.Ctx) error {
	next := c.Query("next")
	// ruleid: vygl.go.fiber.open-redirect
	return c.Redirect(next)
}

func redirectWithCode(c *fiber.Ctx) error {
	target := c.FormValue("target")
	// ruleid: vygl.go.fiber.open-redirect
	return c.Redirect(target, fiber.StatusFound)
}

func setLocation(c *fiber.Ctx) error {
	url := c.Query("url")
	// ruleid: vygl.go.fiber.open-redirect
	c.Set("Location", url)
	return c.SendStatus(302)
}

var allowedDests = map[string]string{"home": "/home", "profile": "/profile"}

func redirectSafe(c *fiber.Ctx) error {
	key := c.Query("dest")
	// ok: vygl.go.fiber.open-redirect
	return c.Redirect(allowedDests[key])
}

func redirectPage(c *fiber.Ctx) error {
	page, _ := strconv.Atoi(c.Query("page"))
	// ok: vygl.go.fiber.open-redirect
	return c.Redirect(fmt.Sprintf("/list?page=%d", page))
}

// Same-shaped method calls on non-request values: must NOT be a taint source.
type linkStore struct{}

func (s *linkStore) Get(k string) string { return k }

type wsSession struct{}

func (w *wsSession) Redirect(url string) error { return nil }

func drainLinks(s *linkStore, w *wsSession) error {
	next := s.Get("next")
	// ok: vygl.go.fiber.open-redirect
	return w.Redirect(next)
}
