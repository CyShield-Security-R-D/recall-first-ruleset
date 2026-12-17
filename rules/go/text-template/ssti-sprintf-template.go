package handlers

import (
	"fmt"
	"text/template"
)

func build(user string) *template.Template {
	t := template.New("b")
	// ruleid: vygl.go.text-template.ssti-sprintf-template
	t.Parse(fmt.Sprintf("Welcome %s to the site", user))
	return t
}

func buildNew(user string) (*template.Template, error) {
	// ruleid: vygl.go.text-template.ssti-sprintf-template
	return template.New("n").Parse(fmt.Sprintf("<p>%s</p>", user))
}

func buildVar(user string) *template.Template {
	t := template.New("v")
	// ruleid: vygl.go.text-template.ssti-sprintf-template
	src := fmt.Sprintf("Hello %s", user)
	t.Parse(src)
	return t
}

// ok: vygl.go.text-template.ssti-sprintf-template
func buildSafe(user string) *template.Template {
	t := template.New("s")
	t.Parse("Hello {{.}}")
	t.Execute(nil, user)
	return t
}
