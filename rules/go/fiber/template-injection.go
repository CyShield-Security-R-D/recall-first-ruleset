package handlers

import (
	"fmt"
	"strconv"
	"text/template"

	"github.com/gofiber/fiber/v2"
)

func renderDynamic(c *fiber.Ctx) error {
	tpl := c.Query("tpl")
	// ruleid: vygl.go.fiber.template-injection
	t, err := template.New("page").Parse("<h1>" + tpl + "</h1>")
	if err != nil {
		return err
	}
	return t.Execute(c.Response().BodyWriter(), nil)
}

func renderBody(c *fiber.Ctx) error {
	body := string(c.Body())
	t := template.New("p")
	// ruleid: vygl.go.fiber.template-injection
	t, err := t.Parse(body)
	if err != nil {
		return err
	}
	return t.Execute(c.Response().BodyWriter(), nil)
}

const pageTpl = "<h1>Hello {{.Name}}</h1>"

func renderSafe(c *fiber.Ctx) error {
	name := c.Query("name")
	// ok: vygl.go.fiber.template-injection
	t, err := template.New("page").Parse(pageTpl)
	if err != nil {
		return err
	}
	return t.Execute(c.Response().BodyWriter(), map[string]string{"Name": name})
}

func renderWidth(c *fiber.Ctx) error {
	w, _ := strconv.Atoi(c.Query("width"))
	// ok: vygl.go.fiber.template-injection
	t, err := template.New("page").Parse(fmt.Sprintf("<div style=\"width:%dpx\">{{.Body}}</div>", w))
	if err != nil {
		return err
	}
	return t.Execute(c.Response().BodyWriter(), nil)
}

// Same-shaped method call on a non-request value: must NOT be a taint source.
type tplStore struct{}

func (s *tplStore) Get(k string) string { return k }

func drainTpls(s *tplStore) error {
	layout := s.Get("layout")
	// ok: vygl.go.fiber.template-injection
	t, err := template.New("layout").Parse(layout)
	_ = t
	return err
}
