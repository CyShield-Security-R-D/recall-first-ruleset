package handlers

import (
	"html/template"
	"net/http"

	"github.com/gin-gonic/gin"
	"github.com/gofiber/fiber/v2"
	"github.com/labstack/echo/v4"
)

var attrTpl = template.Must(template.New("a").Parse(`<div {{.}}>x</div>`))

func widget(w http.ResponseWriter, r *http.Request) {
	a := r.URL.Query().Get("attr")
	// ruleid: vygl.go.text-template.safe-htmlattr-bypass
	attrTpl.Execute(w, template.HTMLAttr(a))
}

func dataAttr(w http.ResponseWriter, r *http.Request) {
	a := r.FormValue("data")
	// ruleid: vygl.go.text-template.safe-htmlattr-bypass
	attr := template.HTMLAttr(a)
	attrTpl.Execute(w, attr)
}

func headerAttr(w http.ResponseWriter, r *http.Request) {
	a := r.Header.Get("X-Attr")
	// ruleid: vygl.go.text-template.safe-htmlattr-bypass
	_ = template.HTMLAttr(a)
}

func ginAttr(c *gin.Context) {
	a := c.Query("attr")
	// ruleid: vygl.go.text-template.safe-htmlattr-bypass
	_ = template.HTMLAttr(a)
}

func echoAttr(c echo.Context) error {
	a := c.QueryParam("attr")
	// ruleid: vygl.go.text-template.safe-htmlattr-bypass
	_ = template.HTMLAttr(a)
	return nil
}

func fiberAttr(c *fiber.Ctx) error {
	a := c.Params("attr")
	// ruleid: vygl.go.text-template.safe-htmlattr-bypass
	_ = template.HTMLAttr(a)
	return nil
}

func safeWidget(w http.ResponseWriter, r *http.Request) {
	a := r.URL.Query().Get("attr")
	// ok: vygl.go.text-template.safe-htmlattr-bypass
	attrTpl.Execute(w, a)
}

func staticAttr(w http.ResponseWriter, r *http.Request) {
	// ok: vygl.go.text-template.safe-htmlattr-bypass
	attrTpl.Execute(w, template.HTMLAttr(`class="box"`))
}
