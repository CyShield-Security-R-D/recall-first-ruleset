package handlers

import (
	"html/template"
	"io/ioutil"
	"net/http"
	"os"
	"path/filepath"
	"strings"

	"github.com/go-chi/chi/v5"
	"github.com/gorilla/mux"
	"github.com/valyala/fasthttp"
)

// --- chi.URLParam sources ---

func chiReadFile(w http.ResponseWriter, r *http.Request) {
	name := chi.URLParam(r, "filename")
	// ruleid: vygl.go.net-http.path-traversal-chi-mux
	data, _ := os.ReadFile("/srv/files/" + name)
	w.Write(data)
}

func chiServeFile(w http.ResponseWriter, r *http.Request) {
	name := chi.URLParam(r, "file")
	// ruleid: vygl.go.net-http.path-traversal-chi-mux
	http.ServeFile(w, r, "/var/www/"+name)
}

func chiWriteFile(w http.ResponseWriter, r *http.Request) {
	name := chi.URLParam(r, "dest")
	// ruleid: vygl.go.net-http.path-traversal-chi-mux
	_ = os.WriteFile("/var/uploads/"+name, []byte("x"), 0644)
}

func chiCreateFile(w http.ResponseWriter, r *http.Request) {
	name := chi.URLParam(r, "dest")
	// ruleid: vygl.go.net-http.path-traversal-chi-mux
	f, _ := os.Create("/var/uploads/" + name)
	if f != nil {
		f.Close()
	}
}

func chiRemove(w http.ResponseWriter, r *http.Request) {
	name := chi.URLParam(r, "target")
	// ruleid: vygl.go.net-http.path-traversal-chi-mux
	_ = os.Remove("/var/data/" + name)
}

func chiMkdir(w http.ResponseWriter, r *http.Request) {
	name := chi.URLParam(r, "dir")
	// ruleid: vygl.go.net-http.path-traversal-chi-mux
	_ = os.Mkdir("/var/uploads/"+name, 0755)
}

func chiStat(w http.ResponseWriter, r *http.Request) {
	name := chi.URLParam(r, "file")
	// ruleid: vygl.go.net-http.path-traversal-chi-mux
	_, _ = os.Stat("/var/data/" + name)
}

func chiIoutilRead(w http.ResponseWriter, r *http.Request) {
	name := chi.URLParam(r, "doc")
	// ruleid: vygl.go.net-http.path-traversal-chi-mux
	data, _ := ioutil.ReadFile("/srv/docs/" + name)
	w.Write(data)
}

func chiTemplate(w http.ResponseWriter, r *http.Request) {
	name := chi.URLParam(r, "tmpl")
	// ruleid: vygl.go.net-http.path-traversal-chi-mux
	tmpl, _ := template.ParseFiles("/templates/" + name)
	_ = tmpl
}

// --- gorilla/mux.Vars sources ---

func muxReadFile(w http.ResponseWriter, r *http.Request) {
	vars := mux.Vars(r)
	name := vars["filename"]
	// ruleid: vygl.go.net-http.path-traversal-chi-mux
	data, _ := os.ReadFile("/srv/files/" + name)
	w.Write(data)
}

func muxServeFile(w http.ResponseWriter, r *http.Request) {
	name := mux.Vars(r)["file"]
	// ruleid: vygl.go.net-http.path-traversal-chi-mux
	http.ServeFile(w, r, filepath.Join("/var/www", name))
}

// --- fasthttp ctx.UserValue sources ---

func fasthttpRead(ctx *fasthttp.RequestCtx) {
	name, _ := ctx.UserValue("filename").(string)
	// ruleid: vygl.go.net-http.path-traversal-chi-mux
	data, _ := os.ReadFile("/srv/files/" + name)
	ctx.Write(data)
}

// --- Safe variants ---

var allowedFiles = map[string]string{"readme": "readme.txt", "license": "license.txt"}

func chiReadFileSafe(w http.ResponseWriter, r *http.Request) {
	name := chi.URLParam(r, "filename")
	if strings.Contains(name, "/") || strings.Contains(name, "..") {
		http.NotFound(w, r)
		return
	}
	// ok: vygl.go.net-http.path-traversal-chi-mux
	data, _ := os.ReadFile("/srv/files/static.txt")
	w.Write(data)
}

func muxReadFileSafe(w http.ResponseWriter, r *http.Request) {
	// ok: vygl.go.net-http.path-traversal-chi-mux
	data, _ := os.ReadFile("/srv/files/index.txt")
	w.Write(data)
}

// Same-shaped UserValue method on a non-fasthttp store: not a request source.
type kvStore struct{}

func (s *kvStore) UserValue(k string) interface{} { return k }

func readFromStore(s *kvStore) {
	name, _ := s.UserValue("file").(string)
	// ok: vygl.go.net-http.path-traversal-chi-mux
	_, _ = os.Stat("/var/data/" + name)
}

// filepath.Base strips directory components: only a basename survives.
func chiReadFileBase(w http.ResponseWriter, r *http.Request) {
	name := filepath.Base(chi.URLParam(r, "filename"))
	// ok: vygl.go.net-http.path-traversal-chi-mux
	data, _ := os.ReadFile("/srv/files/" + name)
	w.Write(data)
}

// Allowlist map lookup breaks the taint before the file read.
func muxReadFileAllowlist(w http.ResponseWriter, r *http.Request) {
	name := allowedFiles[mux.Vars(r)["file"]]
	// ok: vygl.go.net-http.path-traversal-chi-mux
	data, _ := os.ReadFile("/srv/files/" + name)
	w.Write(data)
}
