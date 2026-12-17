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

// A New constructor of another type taking the request value is not a template name.
type auditEntry struct{ msg string }

type auditLog struct{}

func (auditLog) New(msg string) *auditEntry { return &auditEntry{msg: msg} }

var audit auditLog

func recordView(w http.ResponseWriter, r *http.Request) {
	page := r.URL.Query().Get("page")
	// ok: vygl.go.text-template.template-name-injection
	_ = audit.New(page)
	w.WriteHeader(http.StatusNoContent)
}

// An associated template created under a request-chosen name is.
func associated(w http.ResponseWriter, r *http.Request) {
	name := r.FormValue("partial")
	// ruleid: vygl.go.text-template.template-name-injection
	t := views.New(name)
	t.Execute(w, nil)
}

// Tainted: associated template created on a clone held under an unrelated variable name.
func associatedOnClone(w http.ResponseWriter, r *http.Request) {
	root, _ := views.Clone()
	// ruleid: vygl.go.text-template.template-name-injection
	t := root.New(r.URL.Query().Get("partial"))
	t.Execute(w, nil)
}
