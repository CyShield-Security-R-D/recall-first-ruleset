package edge

import (
	"net/http"
	"net/http/httputil"
	"net/url"
)

func tenantProxy() http.Handler {
	// ruleid: vygl.go.ssrf.reverseproxy-director
	return &httputil.ReverseProxy{
		Director: func(out *http.Request) {
			out.URL.Scheme = "http"
			out.URL.Host = out.Header.Get("X-Tenant-Backend")
		},
	}
}

func searchProxy(backend *url.URL) http.Handler {
	rp := httputil.NewSingleHostReverseProxy(backend)
	// ruleid: vygl.go.ssrf.reverseproxy-director
	rp.Director = func(out *http.Request) {
		out.URL.Host = out.Host
		out.URL.Path = "/search" + out.URL.Path
	}
	return rp
}

func catalogProxy() http.Handler {
	// ok: vygl.go.ssrf.reverseproxy-director
	return &httputil.ReverseProxy{
		Director: func(out *http.Request) {
			out.URL.Scheme = "https"
			out.URL.Host = "catalog.svc.cluster.local:8443"
			out.Header.Del("Cookie")
		},
	}
}

func mediaProxy(backend *url.URL) http.Handler {
	rp := httputil.NewSingleHostReverseProxy(backend)
	// ok: vygl.go.ssrf.reverseproxy-director
	rp.Director = func(out *http.Request) {
		out.URL.Scheme = "https"
		out.URL.Host = "media.svc.cluster.local"
	}
	return rp
}

func rewriteProxy(backend *url.URL) http.Handler {
	// ok: vygl.go.ssrf.reverseproxy-director
	return &httputil.ReverseProxy{
		Rewrite: func(pr *httputil.ProxyRequest) { pr.SetURL(backend) },
	}
}
