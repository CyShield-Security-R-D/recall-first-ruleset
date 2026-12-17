package handlers

import (
	"html/template"
	"net/http"

	"github.com/gin-gonic/gin"
	"github.com/gofiber/fiber/v2"
	"github.com/labstack/echo/v4"
	"github.com/microcosm-cc/bluemonday"
)

var tpl = template.Must(template.New("t").Parse(`<div>{{.}}</div>`))

func bio(w http.ResponseWriter, r *http.Request) {
	b := r.FormValue("bio")
	// ruleid: vygl.go.text-template.safe-html-bypass
	tpl.Execute(w, template.HTML(b))
}

func header(w http.ResponseWriter, r *http.Request) {
	h := r.Header.Get("X-Note")
	// ruleid: vygl.go.text-template.safe-html-bypass
	note := template.HTML(h)
	tpl.Execute(w, note)
}

func pathReflect(w http.ResponseWriter, r *http.Request) {
	p := r.URL.Path
	// ruleid: vygl.go.text-template.safe-html-bypass
	tpl.Execute(w, template.HTML(p))
}

func cookieReflect(w http.ResponseWriter, r *http.Request) {
	c, _ := r.Cookie("session")
	// ruleid: vygl.go.text-template.safe-html-bypass
	tpl.Execute(w, template.HTML(c.Value))
}

func ginBio(c *gin.Context) {
	b := c.PostForm("bio")
	// ruleid: vygl.go.text-template.safe-html-bypass
	tpl.Execute(c.Writer, template.HTML(b))
}

func ginParam(c *gin.Context) {
	p := c.Param("id")
	// ruleid: vygl.go.text-template.safe-html-bypass
	tpl.Execute(c.Writer, template.HTML(p))
}

func echoQuery(c echo.Context) error {
	q := c.QueryParam("q")
	// ruleid: vygl.go.text-template.safe-html-bypass
	tpl.Execute(c.Response(), template.HTML(q))
	return nil
}

func fiberQuery(c *fiber.Ctx) error {
	q := c.Query("q")
	// ruleid: vygl.go.text-template.safe-html-bypass
	_ = template.HTML(q)
	return nil
}

func sanitized(w http.ResponseWriter, r *http.Request) {
	b := r.FormValue("bio")
	clean := bluemonday.UGCPolicy().Sanitize(b)
	// ok: vygl.go.text-template.safe-html-bypass
	tpl.Execute(w, template.HTML(clean))
}

func constant(w http.ResponseWriter, r *http.Request) {
	// ok: vygl.go.text-template.safe-html-bypass
	tpl.Execute(w, template.HTML("<b>static</b>"))
}
