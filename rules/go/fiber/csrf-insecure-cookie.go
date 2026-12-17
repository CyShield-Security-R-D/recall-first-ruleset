package main

import (
	"github.com/gofiber/fiber/v2"
	"github.com/gofiber/fiber/v2/middleware/csrf"
)

func csrfInsecure(app *fiber.App) {
	// ruleid: vygl.go.fiber.csrf-insecure-cookie
	app.Use(csrf.New(csrf.Config{
		CookieName:   "csrf_",
		CookieSecure: false,
	}))
}

func csrfSameSiteNone(app *fiber.App) {
	// ruleid: vygl.go.fiber.csrf-insecure-cookie
	app.Use(csrf.New(csrf.Config{
		CookieName:     "csrf_",
		CookieSameSite: "None",
	}))
}

func csrfSecure(app *fiber.App) {
	// ok: vygl.go.fiber.csrf-insecure-cookie
	app.Use(csrf.New(csrf.Config{
		CookieName:     "csrf_",
		CookieSecure:   true,
		CookieSameSite: "Lax",
	}))
}
