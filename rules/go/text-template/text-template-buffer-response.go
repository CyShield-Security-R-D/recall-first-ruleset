package handlers

import (
	"bytes"
	"io"
	"net/http"
	"os"
	"text/template"

	htmltemplate "html/template"
)

var t = template.Must(template.New("p").Parse(`<h1>{{.}}</h1>`))

func renderBytes(w http.ResponseWriter, r *http.Request) {
	name := r.URL.Query().Get("name")
	var buf bytes.Buffer
	// ruleid: vygl.go.text-template.text-template-buffer-response
	t.Execute(&buf, name)
	w.Write(buf.Bytes())
}

func renderString(w http.ResponseWriter, r *http.Request) {
	name := r.FormValue("name")
	var buf bytes.Buffer
	// ruleid: vygl.go.text-template.text-template-buffer-response
	t.Execute(&buf, name)
	io.WriteString(w, buf.String())
}

// ok: vygl.go.text-template.text-template-buffer-response
func renderToFile(path string, name string) error {
	var buf bytes.Buffer
	t.Execute(&buf, name)
	return os.WriteFile(path, buf.Bytes(), 0o600)
}

func renderHTMLSafe(w http.ResponseWriter, r *http.Request) {
	name := r.URL.Query().Get("name")
	var buf bytes.Buffer
	ht := htmltemplate.Must(htmltemplate.New("p").Parse(`<h1>{{.}}</h1>`))
	// todook: vygl.go.text-template.text-template-buffer-response
	ht.Execute(&buf, name)
	w.Write(buf.Bytes())
}
