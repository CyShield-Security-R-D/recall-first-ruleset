package handlers

import (
	"net/http"
	"strconv"
)

func setContentType(w http.ResponseWriter, r *http.Request) {
	format := r.URL.Query().Get("format")
	// ruleid: vygl.go.net-http.header-injection
	w.Header().Set("Content-Type", format)
	w.Write([]byte("ok"))
}

func reflectOrigin(w http.ResponseWriter, r *http.Request) {
	origin := r.Header.Get("Origin")
	allowed := origin
	if allowed == "" {
		allowed = "*"
	}
	// ruleid: vygl.go.net-http.header-injection
	w.Header().Add("Access-Control-Allow-Origin", r.FormValue("o"))
}

func setContentTypeSafe(w http.ResponseWriter, r *http.Request) {
	ct := "text/plain"
	switch r.URL.Query().Get("format") {
	case "json":
		ct = "application/json"
	case "xml":
		ct = "application/xml"
	}
	// ok: vygl.go.net-http.header-injection
	w.Header().Set("Content-Type", ct)
}

// Same-shaped method on a non-request type: not an HTTP source.
type headerForm struct{}

func (f *headerForm) FormValue(k string) string { return k }

func applyConfiguredHeader(w http.ResponseWriter, f *headerForm) {
	v := f.FormValue("content-type")
	// ok: vygl.go.net-http.header-injection
	w.Header().Set("Content-Type", v)
}

// Allowlist map lookup breaks the taint before the header write.
var contentTypes = map[string]string{"json": "application/json", "xml": "application/xml"}

func setContentTypeAllowlist(w http.ResponseWriter, r *http.Request) {
	ct := contentTypes[r.URL.Query().Get("format")]
	// ok: vygl.go.net-http.header-injection
	w.Header().Set("Content-Type", ct)
}

// Numeric parse breaks the taint before the header write.
func setRetryAfter(w http.ResponseWriter, r *http.Request) {
	n, _ := strconv.Atoi(r.URL.Query().Get("retry"))
	// ok: vygl.go.net-http.header-injection
	w.Header().Set("Retry-After", strconv.Itoa(n))
}
