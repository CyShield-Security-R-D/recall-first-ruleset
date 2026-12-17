package handlers

import (
	"io"
	"net/http"
)

func fetch(w http.ResponseWriter, r *http.Request) {
	target := r.URL.Query().Get("url")
	// ruleid: vygl.go.net-http.ssrf
	resp, err := http.Get(target)
	if err != nil {
		http.Error(w, "fetch failed", http.StatusBadGateway)
		return
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(resp.Body)
	w.Write(body)
}

func proxy(w http.ResponseWriter, r *http.Request) {
	u := r.FormValue("endpoint")
	// ruleid: vygl.go.net-http.ssrf
	req, _ := http.NewRequestWithContext(r.Context(), http.MethodGet, u, nil)
	resp, _ := http.DefaultClient.Do(req)
	defer resp.Body.Close()
}

func fetchSafe(w http.ResponseWriter, r *http.Request) {
	var base string
	switch r.URL.Query().Get("svc") {
	case "images":
		base = "https://images.internal/api"
	case "docs":
		base = "https://docs.internal/api"
	default:
		http.Error(w, "unknown service", http.StatusBadRequest)
		return
	}
	// ok: vygl.go.net-http.ssrf
	resp, err := http.Get(base)
	if err != nil {
		return
	}
	defer resp.Body.Close()
}

// Same-shaped method on a non-request config type: not an HTTP source.
type endpointConfig struct{}

func (c *endpointConfig) FormValue(k string) string { return "https://internal/" + k }

func fetchFromConfig(c *endpointConfig) {
	// ok: vygl.go.net-http.ssrf
	resp, _ := http.Get(c.FormValue("service"))
	if resp != nil {
		resp.Body.Close()
	}
}

// Allowlist map lookup breaks the taint before the outbound request.
var serviceURLs = map[string]string{"images": "https://images.internal/api"}

func fetchAllowlist(w http.ResponseWriter, r *http.Request) {
	base := serviceURLs[r.URL.Query().Get("svc")]
	// ok: vygl.go.net-http.ssrf
	resp, _ := http.Get(base)
	if resp != nil {
		resp.Body.Close()
	}
}
