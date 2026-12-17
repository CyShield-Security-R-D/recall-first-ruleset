package handlers

import (
	"net/http"
	"text/template"
)

// Attacker controls the template body -> SSTI.
func greet(w http.ResponseWriter, r *http.Request) {
	name := r.URL.Query().Get("name")
	tmplText := "Hello " + name
	t := template.New("g")
	// ruleid: vygl.go.text-template.ssti-parse-user-input
	t.Parse(tmplText)
	t.Execute(w, nil)
}

func render(w http.ResponseWriter, r *http.Request) {
	body := r.FormValue("template")
	// ruleid: vygl.go.text-template.ssti-parse-user-input
	tmpl, _ := template.New("r").Parse(body)
	tmpl.Execute(w, nil)
}

func fromFile(w http.ResponseWriter, r *http.Request) {
	name := r.URL.Query().Get("file")
	// ruleid: vygl.go.text-template.ssti-parse-user-input
	t, _ := template.ParseFiles(name)
	t.Execute(w, nil)
}

// ok: vygl.go.text-template.ssti-parse-user-input
func safe(w http.ResponseWriter, r *http.Request) {
	name := r.URL.Query().Get("name")
	t := template.Must(template.New("s").Parse("Hello {{.}}"))
	t.Execute(w, name)
}
