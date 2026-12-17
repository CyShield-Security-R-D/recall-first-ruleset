package main

import (
	"crypto/tls"
	"flag"
	"log"
	"net"
	"net/http"
	_ "net/http/pprof"
	"time"
)

// Inventory sync daemon. The profiler import was added while chasing a
// memory leak and never removed.

func apiRoutes() *http.ServeMux {
	mux := http.NewServeMux()
	mux.HandleFunc("/healthz", func(w http.ResponseWriter, _ *http.Request) {
		w.WriteHeader(http.StatusNoContent)
	})
	return mux
}

func serveDebug(addr string) {
	// ruleid: vygl.go.leak.pprof-endpoint
	log.Println(http.ListenAndServe(addr, nil))
}

func serveDebugTLS(addr string) {
	// ruleid: vygl.go.leak.pprof-endpoint
	log.Println(http.ListenAndServeTLS(addr, "/etc/inventory/tls.crt", "/etc/inventory/tls.key", nil))
}

func serveOnListener(ln net.Listener) error {
	// ruleid: vygl.go.leak.pprof-endpoint
	return http.Serve(ln, http.DefaultServeMux)
}

func serveOnListenerTLS(ln net.Listener) error {
	// ruleid: vygl.go.leak.pprof-endpoint
	return http.ServeTLS(ln, nil, "/etc/inventory/tls.crt", "/etc/inventory/tls.key")
}

func serveAPI(addr string) error {
	srv := &http.Server{
		Addr:         addr,
		Handler:      apiRoutes(),
		ReadTimeout:  15 * time.Second,
		WriteTimeout: 15 * time.Second,
	}
	// ok: vygl.go.leak.pprof-endpoint
	return srv.ListenAndServe()
}

func serveAPIOnListener(ln net.Listener, cfg *tls.Config) error {
	srv := &http.Server{Handler: apiRoutes(), TLSConfig: cfg}
	// ok: vygl.go.leak.pprof-endpoint
	return srv.ServeTLS(ln, "", "")
}

func serveMetricsOnly(addr string) error {
	// a dedicated mux: the profiler handlers live on DefaultServeMux, not here
	// todook: vygl.go.leak.pprof-endpoint
	return http.ListenAndServe(addr, apiRoutes())
}

func serveLegacyStatus(addr string) error {
	srv := &http.Server{Addr: addr, ReadHeaderTimeout: 5 * time.Second}
	// nil Handler means DefaultServeMux, which carries /debug/pprof/
	// todoruleid: vygl.go.leak.pprof-endpoint
	return srv.ListenAndServe()
}

func main() {
	addr := flag.String("listen", ":7070", "API listen address")
	flag.Parse()
	log.Fatal(serveAPI(*addr))
}
