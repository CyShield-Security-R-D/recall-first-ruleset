package handlers

import (
	"html/template"
	"net/http"

	"github.com/gin-gonic/gin"
	"github.com/gofiber/fiber/v2"
	"github.com/labstack/echo/v4"
)

var urlTpl = template.Must(template.New("u").Parse(`<a href="{{.}}">link</a>`))

func link(w http.ResponseWriter, r *http.Request) {
	u := r.URL.Query().Get("next")
	// ruleid: vygl.go.text-template.safe-url-bypass
	urlTpl.Execute(w, template.URL(u))
}

func avatar(w http.ResponseWriter, r *http.Request) {
	src := r.FormValue("src")
	// ruleid: vygl.go.text-template.safe-url-bypass
	safeURL := template.URL(src)
	urlTpl.Execute(w, safeURL)
}

func refererURL(w http.ResponseWriter, r *http.Request) {
	ref := r.Referer()
	// ruleid: vygl.go.text-template.safe-url-bypass
	_ = template.URL(ref)
}

func ginURL(c *gin.Context) {
	next := c.Query("next")
	// ruleid: vygl.go.text-template.safe-url-bypass
	_ = template.URL(next)
}

func echoURL(c echo.Context) error {
	next := c.QueryParam("next")
	// ruleid: vygl.go.text-template.safe-url-bypass
	_ = template.URL(next)
	return nil
}

func fiberURL(c *fiber.Ctx) error {
	next := c.Query("next")
	// ruleid: vygl.go.text-template.safe-url-bypass
	_ = template.URL(next)
	return nil
}

func safeLink(w http.ResponseWriter, r *http.Request) {
	u := r.URL.Query().Get("next")
	// ok: vygl.go.text-template.safe-url-bypass
	urlTpl.Execute(w, u)
}

func staticURL(w http.ResponseWriter, r *http.Request) {
	// ok: vygl.go.text-template.safe-url-bypass
	urlTpl.Execute(w, template.URL("https://example.com"))
}
