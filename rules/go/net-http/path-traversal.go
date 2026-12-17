package handlers

import (
	"html/template"
	"io/fs"
	"io/ioutil"
	"net/http"
	"os"
	"path/filepath"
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
