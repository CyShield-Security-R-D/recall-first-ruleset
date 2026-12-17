package handlers

import (
	"html/template"
	"io/fs"
	"io/ioutil"
	"net/http"
	"os"
	"path/filepath"
	"strings"
)

// --- SOURCES: r.URL.Query().Get ---

func download(w http.ResponseWriter, r *http.Request) {
	name := r.URL.Query().Get("file")
	path := filepath.Join("/var/data", name)
	// ruleid: vygl.go.net-http.path-traversal
	http.ServeFile(w, r, path)
}

func readDoc(w http.ResponseWriter, r *http.Request) {
	name := r.FormValue("doc")
	// ruleid: vygl.go.net-http.path-traversal
	data, err := os.ReadFile("/srv/docs/" + name)
	if err != nil {
		http.NotFound(w, r)
		return
	}
	w.Write(data)
}

// --- SOURCES: r.URL.Path ---

func serveByPath(w http.ResponseWriter, r *http.Request) {
	p := r.URL.Path
	// ruleid: vygl.go.net-http.path-traversal
	http.ServeFile(w, r, "/var/www"+p)
}

// --- SOURCES: r.Header.Get ---

func serveByHeader(w http.ResponseWriter, r *http.Request) {
	name := r.Header.Get("X-File-Name")
	// ruleid: vygl.go.net-http.path-traversal
	data, _ := os.ReadFile("/srv/files/" + name)
	w.Write(data)
}

// --- SINK: os.WriteFile ---

func writeByQuery(w http.ResponseWriter, r *http.Request) {
	name := r.URL.Query().Get("dest")
	// ruleid: vygl.go.net-http.path-traversal
	_ = os.WriteFile("/var/uploads/"+name, []byte("data"), 0644)
}

// --- SINK: os.Create ---

func createByQuery(w http.ResponseWriter, r *http.Request) {
	name := r.URL.Query().Get("dest")
	// ruleid: vygl.go.net-http.path-traversal
	f, _ := os.Create("/var/uploads/" + name)
	if f != nil {
		f.Close()
	}
}

// --- SINK: os.Remove ---

func removeByQuery(w http.ResponseWriter, r *http.Request) {
	name := r.URL.Query().Get("target")
	// ruleid: vygl.go.net-http.path-traversal
	_ = os.Remove("/var/data/" + name)
}

// --- SINK: os.Mkdir ---

func mkdirByQuery(w http.ResponseWriter, r *http.Request) {
	name := r.FormValue("dir")
	// ruleid: vygl.go.net-http.path-traversal
	_ = os.Mkdir("/var/uploads/"+name, 0755)
}

// --- SINK: os.Stat ---

func statByQuery(w http.ResponseWriter, r *http.Request) {
	name := r.URL.Query().Get("file")
	// ruleid: vygl.go.net-http.path-traversal
	_, _ = os.Stat("/var/data/" + name)
}

// --- SINK: template.ParseFiles ---

func templateByQuery(w http.ResponseWriter, r *http.Request) {
	name := r.URL.Query().Get("tmpl")
	// ruleid: vygl.go.net-http.path-traversal
	tmpl, _ := template.ParseFiles("/templates/" + name)
	_ = tmpl
}

// --- SINK: ioutil.WriteFile ---

func ioutilWriteByQuery(w http.ResponseWriter, r *http.Request) {
	name := r.FormValue("dest")
	// ruleid: vygl.go.net-http.path-traversal
	_ = ioutil.WriteFile("/var/uploads/"+name, []byte("data"), 0644)
}

// --- SINK: fs.ReadFile ---

func fsReadByQuery(w http.ResponseWriter, r *http.Request) {
	name := r.URL.Query().Get("file")
	var fsys fs.FS
	// ruleid: vygl.go.net-http.path-traversal
	_, _ = fs.ReadFile(fsys, name)
}

// --- SAFE variants ---

func downloadSafe(w http.ResponseWriter, r *http.Request) {
	var path string
	switch r.URL.Query().Get("file") {
	case "readme":
		path = "/srv/docs/readme.txt"
	case "license":
		path = "/srv/docs/license.txt"
	default:
		http.NotFound(w, r)
		return
	}
	// ok: vygl.go.net-http.path-traversal
	http.ServeFile(w, r, path)
}

func readBanner(w http.ResponseWriter) {
	// ok: vygl.go.net-http.path-traversal
	data, _ := os.ReadFile("/srv/docs/banner.txt")
	w.Write(data)
}

// Same-shaped method on a non-request form type: not an HTTP source.
type fileForm struct{}

func (f *fileForm) FormValue(k string) string { return k }

func readFromForm(f *fileForm) []byte {
	name := f.FormValue("doc")
	// ok: vygl.go.net-http.path-traversal
	data, _ := os.ReadFile("/srv/docs/" + name)
	return data
}

// filepath.Base strips directory components: only a basename survives.
func downloadBasename(w http.ResponseWriter, r *http.Request) {
	name := filepath.Base(r.URL.Query().Get("file"))
	// ok: vygl.go.net-http.path-traversal
	http.ServeFile(w, r, filepath.Join("/var/data", name))
}

// Allowlist map lookup breaks the taint before the file read.
var docPaths = map[string]string{"readme": "/srv/docs/readme.txt"}

func downloadAllowlist(w http.ResponseWriter, r *http.Request) {
	path := docPaths[r.URL.Query().Get("file")]
	// ok: vygl.go.net-http.path-traversal
	http.ServeFile(w, r, path)
}

// The joined path is checked for containment and rejected when it escapes the root.
func readDocContained(w http.ResponseWriter, r *http.Request) {
	root := "/srv/docs"
	p := filepath.Join(root, r.FormValue("doc"))
	if !strings.HasPrefix(p, root+string(filepath.Separator)) {
		http.Error(w, "forbidden", http.StatusForbidden)
		return
	}
	// ok: vygl.go.net-http.path-traversal
	data, _ := os.ReadFile(p)
	w.Write(data)
}

// A check that only sets a header does not stop the flow.
func readDocNotRejected(w http.ResponseWriter, r *http.Request) {
	root := "/srv/docs"
	p := filepath.Join(root, r.FormValue("doc"))
	if !strings.HasPrefix(p, root+string(filepath.Separator)) {
		w.Header().Set("X-Warning", "outside root")
	}
	// ruleid: vygl.go.net-http.path-traversal
	data, _ := os.ReadFile(p)
	w.Write(data)
}

// A named path validator in the if-with-init form rejects before the file access.
func ensureWithinRoot(root, p string) error { return nil }

func readDocValidated(w http.ResponseWriter, r *http.Request) {
	p := filepath.Join("/srv/docs", r.FormValue("doc"))
	if err := ensureWithinRoot("/srv/docs", p); err != nil {
		http.Error(w, "forbidden", http.StatusForbidden)
		return
	}
	// ok: vygl.go.net-http.path-traversal
	data, _ := os.ReadFile(p)
	w.Write(data)
}

// A negated boolean path validator that rejects is the commonest Go guard idiom.
func isValidFilePath(p string) bool { return false }

// Safe: rejected unless the path validator accepts the value.
func readDocValidatedNegated(w http.ResponseWriter, r *http.Request) {
	p := filepath.Join("/srv/docs", r.FormValue("doc"))
	if !isValidFilePath(p) {
		http.Error(w, "forbidden", http.StatusForbidden)
		return
	}
	// ok: vygl.go.net-http.path-traversal
	data, _ := os.ReadFile(p)
	w.Write(data)
}

// A generic validator whose name says nothing about paths is not trusted.
func validate(v any) error { return nil }

// Tainted: struct/field validation does not constrain "../".
func readDocValidatedGeneric(w http.ResponseWriter, r *http.Request) {
	p := filepath.Join("/srv/docs", r.FormValue("doc"))
	if err := validate(p); err != nil {
		http.Error(w, "forbidden", http.StatusForbidden)
		return
	}
	// ruleid: vygl.go.net-http.path-traversal
	data, _ := os.ReadFile(p)
	w.Write(data)
}
