package main

import "crypto/tls"

func legacyServerConfig() *tls.Config {
	// ruleid: vygl.go.go-stdlib.tls-min-version-insecure
	return &tls.Config{MinVersion: tls.VersionTLS10}
}

func legacyAssign(cfg *tls.Config) {
	// ruleid: vygl.go.go-stdlib.tls-min-version-insecure
	cfg.MinVersion = tls.VersionTLS11
}

// Safe: TLS 1.2 is the minimum acceptable floor.
func modernConfig() *tls.Config {
	// ok: vygl.go.go-stdlib.tls-min-version-insecure
	return &tls.Config{MinVersion: tls.VersionTLS12}
}

// Safe: TLS 1.3 only.
func strictConfig() *tls.Config {
	// ok: vygl.go.go-stdlib.tls-min-version-insecure
	return &tls.Config{MinVersion: tls.VersionTLS13}
}
