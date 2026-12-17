package handlers

import "net/http"

func apiHandler(w http.ResponseWriter, r *http.Request) {
	w.Header().Set("Access-Control-Allow-Credentials", "true")
	// ruleid: vygl.go.net-http.permissive-cors
	w.Header().Set("Access-Control-Allow-Origin", "*")
	w.Write([]byte("{}"))
}

var corsAllow = map[string]bool{
	"https://app.example.com": true,
	"https://admin.example.com": true,
}

func apiHandlerSafe(w http.ResponseWriter, r *http.Request) {
	origin := r.Header.Get("Origin")
	if corsAllow[origin] {
		w.Header().Set("Access-Control-Allow-Credentials", "true")
		// ok: vygl.go.net-http.permissive-cors
		w.Header().Set("Access-Control-Allow-Origin", origin)
	}
	w.Write([]byte("{}"))
}

func publicHandler(w http.ResponseWriter, r *http.Request) {
	// ok: vygl.go.net-http.permissive-cors
	w.Header().Set("Access-Control-Allow-Origin", "*")
	w.Write([]byte("public"))
}

var allowedOrigins = map[string]bool{"https://app.example.com": true}

func isAllowedOrigin(o string) bool { return allowedOrigins[o] }

// Mitigated: credentials are enabled but only vetted allow-list origins are echoed.
func credentialedHandler(w http.ResponseWriter, r *http.Request) {
	origin := r.Header.Get("Origin")
	if isAllowedOrigin(origin) {
		w.Header().Set("Access-Control-Allow-Credentials", "true")
		// ok: vygl.go.net-http.permissive-cors
		w.Header().Set("Access-Control-Allow-Origin", origin)
	}
	w.Write([]byte("{}"))
}
