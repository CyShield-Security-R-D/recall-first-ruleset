package handlers

import (
	htmltemplate "html/template"
	"net/http"
	"text/template"
)

var page = template.Must(template.New("p").Parse(`<html><body><h1>{{.Name}}</h1></body></html>`))

// Rendering an HTML page through text/template gives no auto-escaping -> XSS.
func profile(w http.ResponseWriter, r *http.Request) {
	name := r.URL.Query().Get("name")
	// ruleid: vygl.go.text-template.text-template-html-response
	page.Execute(w, map[string]string{"Name": name})
}

func dashboard(w http.ResponseWriter, r *http.Request) {
	data := r.FormValue("data")
	// ruleid: vygl.go.text-template.text-template-html-response
	page.ExecuteTemplate(w, "p", data)
}

// Inline handler with text/template execute onto the writer.
func mount() {
	http.HandleFunc("/x", func(w http.ResponseWriter, r *http.Request) {
		q := r.URL.Query().Get("q")
		// ruleid: vygl.go.text-template.text-template-html-response
		page.Execute(w, q)
	})
}

// ok: vygl.go.text-template.text-template-html-response
func report(w http.ResponseWriter, r *http.Request) {
	var buf []byte
	w.Header().Set("Content-Type", "text/plain")
	w.Write(buf)
}

// Mitigated: the HTML page is rendered through html/template, which applies
// contextual auto-escaping. text/template above is still used for plain text.
var htmlPage = htmltemplate.Must(htmltemplate.New("p").Parse(`<html><body><h1>{{.Name}}</h1></body></html>`))

func profileSafe(w http.ResponseWriter, r *http.Request) {
	name := r.URL.Query().Get("name")
	// ok: vygl.go.text-template.text-template-html-response
	htmlPage.Execute(w, map[string]string{"Name": name})
}
