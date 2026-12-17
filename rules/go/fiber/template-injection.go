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

// Parse methods of other packages are not template parsers.
type idParser struct{}

func (idParser) Parse(s string) (int64, error) { return strconv.ParseInt(s, 10, 64) }

var ids idParser

func lookupByID(c *fiber.Ctx) error {
	raw := c.Params("id")
	// ok: vygl.go.fiber.template-injection
	id, err := ids.Parse(raw)
	if err != nil {
		return fiber.ErrBadRequest
	}
	return c.SendString(strconv.FormatInt(id, 10))
}

// A template handle kept in a struct field is still a template parser.
type renderer struct{ tmpl *template.Template }

func (r *renderer) preview(c *fiber.Ctx) error {
	// ruleid: vygl.go.fiber.template-injection
	t, err := r.tmpl.Parse(c.FormValue("body"))
	if err != nil {
		return err
	}
	return t.Execute(c, nil)
}

// Tainted: the handle is a clone of the shared template under an unrelated name.
func (r *renderer) previewClone(c *fiber.Ctx) error {
	clone, err := r.tmpl.Clone()
	if err != nil {
		return err
	}
	// ruleid: vygl.go.fiber.template-injection
	_, err = clone.Parse(c.FormValue("body"))
	return err
}

// Tainted: builder chain of any depth, and an associated template created inline.
func (r *renderer) previewChain(c *fiber.Ctx) error {
	// ruleid: vygl.go.fiber.template-injection
	if _, err := template.New("x").Funcs(nil).Option("missingkey=error").Parse(c.Query("t")); err != nil {
		return err
	}
	// ruleid: vygl.go.fiber.template-injection
	_, err := r.tmpl.New("partial").Parse(c.Query("p"))
	return err
}
