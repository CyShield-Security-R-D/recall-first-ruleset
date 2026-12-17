package handlers

import (
	"github.com/gofiber/fiber/v2"
)

func loginNoHTTPOnly(c *fiber.Ctx) error {
	// ruleid: vygl.go.fiber.insecure-cookie
	c.Cookie(&fiber.Cookie{
		Name:     "session",
		Value:    "tok",
		HTTPOnly: false,
	})
	return c.SendStatus(200)
}

func loginNoSecure(c *fiber.Ctx) error {
	// ruleid: vygl.go.fiber.insecure-cookie
	c.Cookie(&fiber.Cookie{
		Name:   "session",
		Value:  "tok",
		Secure: false,
	})
	return c.SendStatus(200)
}

func loginSameSiteNone(c *fiber.Ctx) error {
	// ruleid: vygl.go.fiber.insecure-cookie
	c.Cookie(&fiber.Cookie{
		Name:     "session",
		Value:    "tok",
		SameSite: "None",
	})
	return c.SendStatus(200)
}

func loginSafe(c *fiber.Ctx) error {
	// ok: vygl.go.fiber.insecure-cookie
	c.Cookie(&fiber.Cookie{
		Name:     "session",
		Value:    "tok",
		HTTPOnly: true,
		Secure:   true,
		SameSite: "Lax",
	})
	return c.SendStatus(200)
}
