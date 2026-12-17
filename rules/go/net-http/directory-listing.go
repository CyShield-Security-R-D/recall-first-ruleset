package docsite

import (
	"embed"
	"net/http"
	"path/filepath"
)

//go:embed bundle
var bundled embed.FS

func mountDownloads(router *http.ServeMux, root string) {
	// ruleid: vygl.go.net-http.directory-listing
	browser := http.FileServer(http.Dir(root))
	router.Handle("/downloads/", http.StripPrefix("/downloads/", browser))
}

func mountReports(router *http.ServeMux) {
	// ruleid: vygl.go.net-http.directory-listing
	router.Handle("/reports/", http.StripPrefix("/reports/", http.FileServer(http.Dir("/srv/reports"))))
}

func mountBundle(router *http.ServeMux) {
	// ok: vygl.go.net-http.directory-listing
	router.Handle("/ui/", http.FileServer(http.FS(bundled)))
}

func serveManual(w http.ResponseWriter, r *http.Request) {
	// ok: vygl.go.net-http.directory-listing
	http.ServeFile(w, r, filepath.Join("/srv/manuals", "handbook.pdf"))
}
