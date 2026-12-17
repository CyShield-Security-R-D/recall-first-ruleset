package handlers

import (
	"html/template"
	"os"

	"github.com/gin-gonic/gin"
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
