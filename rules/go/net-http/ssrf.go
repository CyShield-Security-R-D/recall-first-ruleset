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

// The destination is checked by a URL validator and the request is rejected on failure.
func validateOutboundURL(raw string) error { return nil }

func fetchValidated(w http.ResponseWriter, r *http.Request)  {
	target := r.URL.Query().Get("url")
	if err := validateOutboundURL(target); err != nil {
		return 
	}
	// ok: vygl.go.net-http.ssrf
	resp, err := http.Get(target)
	if err == nil {
		resp.Body.Close()
	}
	return 
}

// A validator whose verdict is ignored does not stop the flow.
func fetchValidatedIgnored(w http.ResponseWriter, r *http.Request)  {
	target := r.URL.Query().Get("url")
	_ = validateOutboundURL(target)
	// ruleid: vygl.go.net-http.ssrf
	resp, err := http.Get(target)
	if err == nil {
		resp.Body.Close()
	}
	return 
}

// A destination allow-list helper used as a negated guard rejects before the request.
func isAllowedHost(raw string) bool { return false }

func fetchAllowedHost(w http.ResponseWriter, r *http.Request) {
	target := r.URL.Query().Get("url")
	if !isAllowedHost(target) {
		http.Error(w, "forbidden", http.StatusForbidden)
		return
	}
	// ok: vygl.go.net-http.ssrf
	resp, err := http.Get(target)
	if err == nil {
		resp.Body.Close()
	}
}

// A syntax-only check says nothing about WHERE the request goes: still SSRF.
func isValidURL(raw string) bool { return raw != "" }

func fetchSyntaxChecked(w http.ResponseWriter, r *http.Request) {
	target := r.URL.Query().Get("url")
	if !isValidURL(target) {
		http.Error(w, "bad url", http.StatusBadRequest)
		return
	}
	// ruleid: vygl.go.net-http.ssrf
	resp, err := http.Get(target)
	if err == nil {
		resp.Body.Close()
	}
}
