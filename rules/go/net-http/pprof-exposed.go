package main

import "net/http"

// ruleid: vygl.go.net-http.pprof-exposed
import _ "net/http/pprof"

func main() {
	http.ListenAndServe(":8080", nil)
}

// ok: vygl.go.net-http.pprof-exposed
var _ = http.DefaultServeMux
