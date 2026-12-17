package handlers

import (
	"crypto/tls"
	"net/http"
)

func backendClientInsecure() *http.Client {
	// ruleid: vygl.go.gin-echo.insecure-skip-verify
	tr := &http.Transport{TLSClientConfig: &tls.Config{InsecureSkipVerify: true}}
	return &http.Client{Transport: tr}
}

func backendClientSecure() *http.Client {
	// ok: vygl.go.gin-echo.insecure-skip-verify
	tr := &http.Transport{TLSClientConfig: &tls.Config{MinVersion: tls.VersionTLS13}}
	return &http.Client{Transport: tr}
}
