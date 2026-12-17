package main

import (
	"net/http"
	_ "net/http/pprof"
)

func serveDefault() {
	// ruleid: vygl.go.go-stdlib.pprof-exposed-handler
	http.ListenAndServe(":8080", nil)
}

func serveDefaultTLS() {
	// ruleid: vygl.go.go-stdlib.pprof-exposed-handler
	http.ListenAndServeTLS(":8443", "cert.pem", "key.pem", nil)
}

// Safe: an explicit, application-defined mux that does not include the
// pprof side-effect registrations.
func serveAppMux() {
	mux := http.NewServeMux()
	mux.HandleFunc("/healthz", func(w http.ResponseWriter, r *http.Request) {})
	// ok: vygl.go.go-stdlib.pprof-exposed-handler
	http.ListenAndServe(":8080", mux)
}
