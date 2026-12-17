package handlers

import (
	"github.com/gin-contrib/cors"
	"github.com/gin-gonic/gin"
	"github.com/labstack/echo/v4"
	"github.com/labstack/echo/v4/middleware"
)

func ginCORSBad() gin.HandlerFunc {
	// ruleid: vygl.go.gin-echo.cors-wildcard-credentials
	return cors.New(cors.Config{
		AllowOrigins:     []string{"*"},
		AllowMethods:     []string{"GET", "POST"},
		AllowCredentials: true,
	})
}

func echoCORSBad(e *echo.Echo) {
	// ruleid: vygl.go.gin-echo.cors-wildcard-credentials
	e.Use(middleware.CORSWithConfig(middleware.CORSConfig{
		AllowOrigins:     []string{"*"},
		AllowCredentials: true,
	}))
}

func ginCORSSafe() gin.HandlerFunc {
	// ok: vygl.go.gin-echo.cors-wildcard-credentials
	return cors.New(cors.Config{
		AllowOrigins:     []string{"https://app.example.com"},
		AllowCredentials: true,
	})
}

func ginCORSWildcardNoCreds() gin.HandlerFunc {
	// ok: vygl.go.gin-echo.cors-wildcard-credentials
	return cors.New(cors.Config{
		AllowOrigins:     []string{"*"},
		AllowCredentials: false,
	})
}

// Mitigation named by the message: replace the wildcard with an explicit
// allow-list of trusted origins while keeping AllowCredentials enabled.
var allowedOrigins = []string{"https://app.example.com", "https://admin.example.com"}

func echoCORSAllowList(e *echo.Echo) {
	// ok: vygl.go.gin-echo.cors-wildcard-credentials
	e.Use(middleware.CORSWithConfig(middleware.CORSConfig{
		AllowOrigins:     []string{"https://app.example.com", "https://admin.example.com"},
		AllowCredentials: true,
	}))
}

func ginCORSAllowListVar() gin.HandlerFunc {
	// ok: vygl.go.gin-echo.cors-wildcard-credentials
	return cors.New(cors.Config{
		AllowOrigins:     allowedOrigins,
		AllowMethods:     []string{"GET", "POST"},
		AllowCredentials: true,
	})
}
