package main

import (
	"strings"

	"github.com/gofiber/fiber/v2"
	"github.com/gofiber/fiber/v2/middleware/cors"
)

func setupInsecure(app *fiber.App) {
	// ruleid: vygl.go.fiber.cors-wildcard-credentials
	app.Use(cors.New(cors.Config{
		AllowOrigins:     "*",
		AllowCredentials: true,
	}))
}

func setupSafe(app *fiber.App) {
	// ok: vygl.go.fiber.cors-wildcard-credentials
	app.Use(cors.New(cors.Config{
		AllowOrigins:     "https://app.example.com,https://admin.example.com",
		AllowCredentials: true,
	}))
}

func setupPublic(app *fiber.App) {
	// ok: vygl.go.fiber.cors-wildcard-credentials
	app.Use(cors.New(cors.Config{
		AllowOrigins:     "*",
		AllowCredentials: false,
	}))
}

// Mitigation named by the rule message: explicit allow-list of trusted origins
// instead of the "*" wildcard, credentials still enabled.
var allowedOrigins = []string{"https://app.example.com", "https://admin.example.com"}

func setupAllowList(app *fiber.App) {
	// ok: vygl.go.fiber.cors-wildcard-credentials
	app.Use(cors.New(cors.Config{
		AllowOrigins:     strings.Join(allowedOrigins, ","),
		AllowCredentials: true,
	}))
}
