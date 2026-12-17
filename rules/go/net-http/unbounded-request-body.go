package handlers

import (
	"io"
	"net/http"
)

func upload(w http.ResponseWriter, r *http.Request) {
	// ruleid: vygl.go.net-http.unbounded-request-body
	body, err := io.ReadAll(r.Body)
	if err != nil {
		http.Error(w, "bad body", http.StatusBadRequest)
		return
	}
	_ = body
}

func uploadSafe(w http.ResponseWriter, r *http.Request) {
	r.Body = http.MaxBytesReader(w, r.Body, 1<<20)
	// ok: vygl.go.net-http.unbounded-request-body
	body, err := io.ReadAll(r.Body)
	if err != nil {
		http.Error(w, "too large", http.StatusRequestEntityTooLarge)
		return
	}
	_ = body
}
