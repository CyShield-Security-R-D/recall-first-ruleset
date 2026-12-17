package handlers

import (
	"net/http"
	"time"
)

func startInsecure() error {
	// ruleid: vygl.go.net-http.missing-server-timeouts
	srv := &http.Server{
		Addr:    ":8080",
		Handler: http.DefaultServeMux,
	}
	return srv.ListenAndServe()
}

func startSecure() error {
	// ok: vygl.go.net-http.missing-server-timeouts
	srv := &http.Server{
		Addr:              ":8080",
		Handler:           http.DefaultServeMux,
		ReadTimeout:       5 * time.Second,
		ReadHeaderTimeout: 2 * time.Second,
		WriteTimeout:      10 * time.Second,
		IdleTimeout:       120 * time.Second,
	}
	return srv.ListenAndServe()
}
