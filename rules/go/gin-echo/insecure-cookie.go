package handlers

import (
	"net/http"

	"github.com/gin-gonic/gin"
)

func ginSetCookieInsecure(c *gin.Context) {
	// ruleid: vygl.go.gin-echo.insecure-cookie
	c.SetCookie("session", "abc123", 3600, "/", "example.com", false, true)
}

func ginSetCookieNoHTTPOnly(c *gin.Context) {
	// ruleid: vygl.go.gin-echo.insecure-cookie
	c.SetCookie("session", "abc123", 3600, "/", "example.com", true, false)
}

func setRawCookie(w http.ResponseWriter) {
	// ruleid: vygl.go.gin-echo.insecure-cookie
	http.SetCookie(w, &http.Cookie{
		Name:     "session",
		Value:    "abc123",
		HttpOnly: false,
	})
}

func ginSetCookieSecure(c *gin.Context) {
	// ok: vygl.go.gin-echo.insecure-cookie
	c.SetCookie("session", "abc123", 3600, "/", "example.com", true, true)
}
