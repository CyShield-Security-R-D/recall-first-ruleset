package handlers

import (
	"html/template"
	"net/http"

	"github.com/gin-gonic/gin"
	"github.com/gofiber/fiber/v2"
	"github.com/labstack/echo/v4"
)

var jsTpl = template.Must(template.New("j").Parse(`<script>var x = {{.}};</script>`))

func config(w http.ResponseWriter, r *http.Request) {
	v := r.URL.Query().Get("v")
	// ruleid: vygl.go.text-template.safe-js-bypass
	jsTpl.Execute(w, template.JS(v))
}

func label(w http.ResponseWriter, r *http.Request) {
	s := r.FormValue("label")
	// ruleid: vygl.go.text-template.safe-js-bypass
	jsTpl.Execute(w, template.JSStr(s))
}

func ginConfig(c *gin.Context) {
	v := c.Query("v")
	// ruleid: vygl.go.text-template.safe-js-bypass
	_ = template.JS(v)
}

func ginParam(c *gin.Context) {
	p := c.Param("p")
	// ruleid: vygl.go.text-template.safe-js-bypass
	_ = template.JSStr(p)
}

func echoScript(c echo.Context) error {
	s := c.QueryParam("s")
	// ruleid: vygl.go.text-template.safe-js-bypass
	_ = template.JS(s)
	return nil
}

func fiberScript(c *fiber.Ctx) error {
	s := c.Params("s")
	// ruleid: vygl.go.text-template.safe-js-bypass
	_ = template.JS(s)
	return nil
}

func safe(w http.ResponseWriter, r *http.Request) {
	v := r.URL.Query().Get("v")
	// ok: vygl.go.text-template.safe-js-bypass
	jsTpl.Execute(w, v)
}

func staticJS(w http.ResponseWriter, r *http.Request) {
	// ok: vygl.go.text-template.safe-js-bypass
	jsTpl.Execute(w, template.JS("1 + 1"))
}
