package main

import (
	"html/template"
	"io/fs"
	"io/ioutil"
	"net/http"
	"os"
	"path/filepath"
)

func download(w http.ResponseWriter, r *http.Request) {
	name := r.URL.Query().Get("file")
	// ruleid: vygl.go.go-stdlib.http-path-traversal
	http.ServeFile(w, r, "/var/www/files/"+name)
}

func readDoc(w http.ResponseWriter, r *http.Request) {
	name := r.FormValue("doc")
	// ruleid: vygl.go.go-stdlib.http-path-traversal
	data, _ := os.ReadFile("/srv/docs/" + name)
	w.Write(data)
}

func serveByURLPath(w http.ResponseWriter, r *http.Request) {
	p := r.URL.Path
	// ruleid: vygl.go.go-stdlib.http-path-traversal
	http.ServeFile(w, r, "/var/www"+p)
}

func writeByQuery(w http.ResponseWriter, r *http.Request) {
	name := r.PostFormValue("dest")
	// ruleid: vygl.go.go-stdlib.http-path-traversal
	_ = os.WriteFile("/var/uploads/"+name, []byte("data"), 0644)
}

func createByQuery(w http.ResponseWriter, r *http.Request) {
	name := r.URL.Query().Get("dest")
	// ruleid: vygl.go.go-stdlib.http-path-traversal
	f, _ := os.Create("/var/uploads/" + name)
	if f != nil {
		f.Close()
	}
}

func removeByHeader(w http.ResponseWriter, r *http.Request) {
	name := r.Header.Get("X-Target")
	// ruleid: vygl.go.go-stdlib.http-path-traversal
	_ = os.Remove("/var/data/" + name)
}

func mkdirByQuery(w http.ResponseWriter, r *http.Request) {
	name := r.URL.Query().Get("dir")
	// ruleid: vygl.go.go-stdlib.http-path-traversal
	_ = os.MkdirAll("/var/uploads/"+name, 0755)
}

func statByQuery(w http.ResponseWriter, r *http.Request) {
	name := r.URL.Query().Get("file")
	// ruleid: vygl.go.go-stdlib.http-path-traversal
	_, _ = os.Stat("/var/data/" + name)
}

func templateByQuery(w http.ResponseWriter, r *http.Request) {
	name := r.URL.Query().Get("tmpl")
	// ruleid: vygl.go.go-stdlib.http-path-traversal
	tmpl, _ := template.ParseFiles("/templates/" + name)
	_ = tmpl
}

func ioutilByQuery(w http.ResponseWriter, r *http.Request) {
	name := r.FormValue("doc")
	// ruleid: vygl.go.go-stdlib.http-path-traversal
	data, _ := ioutil.ReadFile("/srv/docs/" + name)
	w.Write(data)
}

func fsReadByQuery(w http.ResponseWriter, r *http.Request) {
	name := r.URL.Query().Get("file")
	var fsys fs.FS
	// ruleid: vygl.go.go-stdlib.http-path-traversal
	_, _ = fs.ReadFile(fsys, name)
}

func pathValueSink(w http.ResponseWriter, r *http.Request) {
	name := r.PathValue("file")
	// ruleid: vygl.go.go-stdlib.http-path-traversal
	data, _ := os.ReadFile("/srv/" + name)
	w.Write(data)
}

// Safe: filepath.Base strips any directory components, neutralizing ../.
func downloadSafe(w http.ResponseWriter, r *http.Request) {
	name := filepath.Base(r.URL.Query().Get("file"))
	// ok: vygl.go.go-stdlib.http-path-traversal
	http.ServeFile(w, r, filepath.Join("/var/www/files", name))
}

// Safe: a constant path with no request input.
func readBanner(w http.ResponseWriter) {
	// ok: vygl.go.go-stdlib.http-path-traversal
	data, _ := os.ReadFile("/srv/docs/banner.txt")
	w.Write(data)
}
