package gateway

import (
	"log"
	"net"
	"net/http"
)

func startMetricsEndpoint(mux *http.ServeMux) {
	// ruleid: vygl.go.cleartext.listen-without-tls
	log.Fatal(http.ListenAndServe("0.0.0.0:9102", mux))
}

func startOnSocket(mux *http.ServeMux) error {
	sock, err := net.Listen("tcp", ":7443")
	if err != nil {
		return err
	}
	// ruleid: vygl.go.cleartext.listen-without-tls
	return http.Serve(sock, mux)
}

func startEncrypted(mux *http.ServeMux, crt, pem string) error {
	// ok: vygl.go.cleartext.listen-without-tls
	return http.ListenAndServeTLS(":8443", crt, pem, mux)
}

func startEncryptedOnSocket(mux *http.ServeMux, crt, pem string) error {
	sock, err := net.Listen("tcp", ":7443")
	if err != nil {
		return err
	}
	// ok: vygl.go.cleartext.listen-without-tls
	return http.ServeTLS(sock, mux, crt, pem)
}
