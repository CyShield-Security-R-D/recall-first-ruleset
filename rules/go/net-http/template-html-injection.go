package handlers

import (
	"html"
	"html/template"
	"io"
	"net/http"
)

var page = template.Must(template.New("p").Parse(`<div>{{.}}</div>`))

func render(w http.ResponseWriter, r *http.Request) {
	bio := r.FormValue("bio")
	// ruleid: vygl.go.net-http.template-html-injection
	page.Execute(w, template.HTML(bio))
}

func renderURL(w http.ResponseWriter, r *http.Request) {
	link := r.URL.Query().Get("link")
	// ruleid: vygl.go.net-http.template-html-injection
	page.Execute(w, template.URL(link))
}

func renderJS(w http.ResponseWriter, r *http.Request) {
	script := r.Header.Get("X-Script")
	// ruleid: vygl.go.net-http.template-html-injection
	page.Execute(w, template.JS(script))
}

func renderJSStr(w http.ResponseWriter, r *http.Request) {
	s := r.URL.Path
	// ruleid: vygl.go.net-http.template-html-injection
	page.Execute(w, template.JSStr(s))
}

func renderCSS(w http.ResponseWriter, r *http.Request) {
	color := r.URL.Query().Get("color")
	// ruleid: vygl.go.net-http.template-html-injection
	page.Execute(w, template.CSS(color))
}

func renderSrcset(w http.ResponseWriter, r *http.Request) {
	imgs := r.PostFormValue("imgs")
	// ruleid: vygl.go.net-http.template-html-injection
	page.Execute(w, template.Srcset(imgs))
}

func renderHTMLAttr(w http.ResponseWriter, r *http.Request) {
	attr := r.PathValue("attr")
	// ruleid: vygl.go.net-http.template-html-injection
	page.Execute(w, template.HTMLAttr(attr))
}

func renderSafe(w http.ResponseWriter, r *http.Request) {
	bio := r.FormValue("bio")
	// ok: vygl.go.net-http.template-html-injection
	page.Execute(w, bio)
}

// Same-shaped method on a non-request store type: not an HTTP source.
type bioStore struct{}

func (s *bioStore) FormValue(k string) string { return k }

func renderStored(w io.Writer, s *bioStore) {
	// ok: vygl.go.net-http.template-html-injection
	page.Execute(w, template.HTML(s.FormValue("bio")))
}

// Explicit escaping before the trusted-type conversion.
func renderEscaped(w http.ResponseWriter, r *http.Request) {
	bio := html.EscapeString(r.FormValue("bio"))
	// ok: vygl.go.net-http.template-html-injection
	page.Execute(w, template.HTML(bio))
}
