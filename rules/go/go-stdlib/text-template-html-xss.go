package main

import (
	"net/http"
	"text/template"
)

func renderProfile(w http.ResponseWriter, r *http.Request) {
	name := r.URL.Query().Get("name")
	t, _ := template.New("profile").Parse("<h1>Hello {{.}}</h1>")
	// ruleid: vygl.go.go-stdlib.text-template-html-xss
	t.Execute(w, name)
}

func renderDashboard(w http.ResponseWriter, r *http.Request) {
	t, _ := template.New("dash").Parse("<div>{{.User}}</div>")
	// ruleid: vygl.go.go-stdlib.text-template-html-xss
	t.ExecuteTemplate(w, "dash", r.FormValue("user"))
}

// Safe: a non-HTML body (e.g. text/plain or JSON-ish) is not an XSS sink.
func renderPlain(w http.ResponseWriter, r *http.Request) {
	w.Header().Set("Content-Type", "text/plain")
	t, _ := template.New("plain").Parse("status={{.}}")
	// ok: vygl.go.go-stdlib.text-template-html-xss
	t.Execute(w, r.FormValue("status"))
}

// Safe: text/template producing HTML into an in-memory buffer (config/email
// rendered elsewhere) is not written to an HTTP response.
func renderConfig() string {
	var sb stringsBuilder
	t, _ := template.New("cfg").Parse("<b>{{.}}</b>")
	// ok: vygl.go.go-stdlib.text-template-html-xss
	t.Execute(&sb, "value")
	return sb.String()
}

type stringsBuilder struct{ s string }

func (b *stringsBuilder) Write(p []byte) (int, error) { b.s += string(p); return len(p), nil }
func (b *stringsBuilder) String() string              { return b.s }

// Mitigated: the value is HTML-escaped with text/template's own
// template.HTMLEscapeString before being rendered into the HTML body.
func renderProfileEscaped(w http.ResponseWriter, r *http.Request) {
	name := r.URL.Query().Get("name")
	t, _ := template.New("profile").Parse("<h1>Hello {{.}}</h1>")
	// ok: vygl.go.go-stdlib.text-template-html-xss
	t.Execute(w, template.HTMLEscapeString(name))
}
