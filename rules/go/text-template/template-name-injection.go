package handlers

import (
	"html/template"
	"net/http"
)

var views = template.Must(template.ParseGlob("views/*.tmpl"))

// Attacker picks which view to render.
func show(w http.ResponseWriter, r *http.Request) {
	name := r.URL.Query().Get("view")
	// ruleid: vygl.go.text-template.template-name-injection
	views.ExecuteTemplate(w, name, nil)
}

func build(w http.ResponseWriter, r *http.Request) {
	name := r.FormValue("name")
	// ruleid: vygl.go.text-template.template-name-injection
	t := template.New(name)
	t.Execute(w, nil)
}

// Allowlist the requested view name via a fixed switch.
func showSafe(w http.ResponseWriter, r *http.Request) {
	name := "home.tmpl"
	switch r.URL.Query().Get("view") {
	case "about":
		name = "about.tmpl"
	case "contact":
		name = "contact.tmpl"
	}
	// ok: vygl.go.text-template.template-name-injection
	views.ExecuteTemplate(w, name, nil)
}

var allowedViews = map[string]string{
	"about":   "about.tmpl",
	"contact": "contact.tmpl",
}

// Map the requested view name through a fixed allowlist map.
func showAllowlisted(w http.ResponseWriter, r *http.Request) {
	name, ok := allowedViews[r.URL.Query().Get("view")]
	if !ok {
		http.NotFound(w, r)
		return
	}
	// ok: vygl.go.text-template.template-name-injection
	views.ExecuteTemplate(w, name, nil)
}
