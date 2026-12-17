package main

import (
	"github.com/gofiber/fiber/v2"
)

func newAppSpoofable() *fiber.App {
	// ruleid: vygl.go.fiber.spoofable-client-ip
	return fiber.New(fiber.Config{
		ProxyHeader: "X-Forwarded-For",
	})
}

func newAppRealIP() *fiber.App {
	// ruleid: vygl.go.fiber.spoofable-client-ip
	return fiber.New(fiber.Config{
		ProxyHeader: "X-Real-IP",
	})
}

func newAppTrusted() *fiber.App {
	// ok: vygl.go.fiber.spoofable-client-ip
	return fiber.New(fiber.Config{
		ProxyHeader:             "X-Forwarded-For",
		EnableTrustedProxyCheck: true,
		TrustedProxies:          []string{"10.0.0.1"},
	})
}

func newAppDefault() *fiber.App {
	// ok: vygl.go.fiber.spoofable-client-ip
	return fiber.New(fiber.Config{
		AppName: "demo",
	})
}
