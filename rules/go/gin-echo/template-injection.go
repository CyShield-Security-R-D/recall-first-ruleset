package handlers

import (
	"html/template"
	"net/url"
	"os"

	"github.com/gin-gonic/gin"
	"github.com/google/uuid"
)

func ginRenderTemplate(c *gin.Context) {
	tmplSrc := c.Query("tmpl")
	// ruleid: vygl.go.gin-echo.template-injection
	t, err := template.New("page").Parse(tmplSrc)
	if err != nil {
		return
	}
	_ = t.Execute(c.Writer, nil)
}

func ginRenderTemplateMust(c *gin.Context) {
	body := c.PostForm("body")
	// ruleid: vygl.go.gin-echo.template-injection
	t := template.Must(template.New("page").Parse(body))
	_ = t.Execute(c.Writer, nil)
}

func ginRenderTemplateSafe(c *gin.Context) {
	name := c.Query("name")
	src, _ := os.ReadFile("/templates/page.tmpl")
	// ok: vygl.go.gin-echo.template-injection
	t, err := template.New("page").Parse(string(src))
	if err != nil {
		return
	}
	_ = t.Execute(c.Writer, map[string]string{"Name": name})
}

// Safe: Parse functions of identifier / version / token packages return a typed value,
// not a template (uuid.Parse of a route parameter is the usual handler prologue).
func ginParseID(c *gin.Context) {
	// ok: vygl.go.gin-echo.template-injection
	id, err := uuid.Parse(c.Param("id"))
	if err != nil {
		return
	}
	_ = id
}

// Tainted: the template handle lives in a handler struct, so no constructor is visible.
type pageHandler struct{ tmpl *template.Template }

func (h *pageHandler) ginRenderField(c *gin.Context) {
	src := c.PostForm("src")
	// ruleid: vygl.go.gin-echo.template-injection
	_, _ = h.tmpl.Parse(src)
}

// Safe: url.Parse of a request value yields a *url.URL, not a template.
func ginParseURL(c *gin.Context) {
	// ok: vygl.go.gin-echo.template-injection
	u, err := url.Parse(c.Query("next"))
	if err != nil {
		return
	}
	_ = u
}

// Tainted: the handle is a clone of a shared base template under an unrelated name.
func (h *pageHandler) ginRenderClone(c *gin.Context) {
	clone, _ := h.tmpl.Clone()
	// ruleid: vygl.go.gin-echo.template-injection
	_, _ = clone.Parse(c.PostForm("src"))
}

// Tainted: builder chain of any depth between the constructor and Parse.
func ginRenderChain(c *gin.Context) {
	// ruleid: vygl.go.gin-echo.template-injection
	_, _ = template.New("x").Funcs(nil).Option("missingkey=error").Parse(c.Query("tmpl"))
}
