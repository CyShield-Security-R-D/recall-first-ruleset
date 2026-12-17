package handlers

import (
	"html/template"
	"net/http"

	"github.com/gin-gonic/gin"
	"github.com/gofiber/fiber/v2"
	"github.com/labstack/echo/v4"
)

var cssTpl = template.Must(template.New("c").Parse(`<div style="color:{{.}}">x</div>`))

func theme(w http.ResponseWriter, r *http.Request) {
	c := r.URL.Query().Get("color")
	// ruleid: vygl.go.text-template.safe-css-bypass
	cssTpl.Execute(w, template.CSS(c))
}

func styleAttr(w http.ResponseWriter, r *http.Request) {
	s := r.FormValue("style")
	// ruleid: vygl.go.text-template.safe-css-bypass
	css := template.CSS(s)
	cssTpl.Execute(w, css)
}

func ginTheme(c *gin.Context) {
	color := c.Query("color")
	// ruleid: vygl.go.text-template.safe-css-bypass
	_ = template.CSS(color)
}

func echoStyle(c echo.Context) error {
	s := c.QueryParam("style")
	// ruleid: vygl.go.text-template.safe-css-bypass
	_ = template.CSS(s)
	return nil
}

func fiberTheme(c *fiber.Ctx) error {
	color := c.Params("color")
	// ruleid: vygl.go.text-template.safe-css-bypass
	_ = template.CSS(color)
	return nil
}

func safeTheme(w http.ResponseWriter, r *http.Request) {
	c := r.URL.Query().Get("color")
	// ok: vygl.go.text-template.safe-css-bypass
	cssTpl.Execute(w, c)
}

func staticCSS(w http.ResponseWriter, r *http.Request) {
	// ok: vygl.go.text-template.safe-css-bypass
	cssTpl.Execute(w, template.CSS("color: red"))
}
