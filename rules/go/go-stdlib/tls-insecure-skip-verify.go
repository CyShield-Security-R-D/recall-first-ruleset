package main

import (
	"crypto/tls"
	"crypto/x509"
	"net/http"
)

func insecureClient() *http.Client {
	// ruleid: vygl.go.go-stdlib.tls-insecure-skip-verify
	tr := &http.Transport{TLSClientConfig: &tls.Config{InsecureSkipVerify: true}}
	return &http.Client{Transport: tr}
}

func insecureAssign() *tls.Config {
	cfg := &tls.Config{MinVersion: tls.VersionTLS12}
	// ruleid: vygl.go.go-stdlib.tls-insecure-skip-verify
	cfg.InsecureSkipVerify = true
	return cfg
}

// Safe: full verification (zero value) and an explicit private CA pool.
func secureClient(pool *x509.CertPool) *http.Client {
	// ok: vygl.go.go-stdlib.tls-insecure-skip-verify
	tr := &http.Transport{TLSClientConfig: &tls.Config{RootCAs: pool, MinVersion: tls.VersionTLS13}}
	return &http.Client{Transport: tr}
}
