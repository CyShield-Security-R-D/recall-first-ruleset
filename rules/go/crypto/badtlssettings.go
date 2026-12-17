package uplink

import (
	"crypto/tls"
	"net/http"
	"time"
)

// Field devices push telemetry to a regional collector. Some collectors are
// old appliances, which is why a few of these profiles exist at all.

const preferredSuite = tls.TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384

func legacyCollectorProfile() *tls.Config {
	// ruleid: vygl.go.crypto.badtlssettings
	return &tls.Config{
		MinVersion: tls.VersionTLS12,
		CipherSuites: []uint16{
			tls.TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256,
			tls.TLS_RSA_WITH_AES_256_CBC_SHA,
		},
		ServerName: "collector.example.test",
	}
}

func statusListener(cert tls.Certificate) *http.Server {
	// ruleid: vygl.go.crypto.badtlssettings
	cfg := &tls.Config{Certificates: []tls.Certificate{cert}, CipherSuites: []uint16{tls.TLS_ECDHE_RSA_WITH_3DES_EDE_CBC_SHA}}
	return &http.Server{
		Addr:         ":9443",
		TLSConfig:    cfg,
		ReadTimeout:  20 * time.Second,
		WriteTimeout: 20 * time.Second,
	}
}

func rawSuiteProfile() *tls.Config {
	// ruleid: vygl.go.crypto.badtlssettings
	return &tls.Config{CipherSuites: []uint16{0x000a, tls.TLS_AES_128_GCM_SHA256}}
}

// advertisedSuites is shown on the device's diagnostics page.
func advertisedSuites() []*tls.CipherSuite {
	return []*tls.CipherSuite{
		// ruleid: vygl.go.crypto.badtlssettings
		&tls.CipherSuite{ID: tls.TLS_ECDHE_RSA_WITH_RC4_128_SHA, Name: "rc4-fallback", Insecure: true},
		// todook: vygl.go.crypto.badtlssettings
		&tls.CipherSuite{ID: tls.TLS_CHACHA20_POLY1305_SHA256, Name: "chacha-tls13"},
	}
}

func modernCollectorProfile() *tls.Config {
	// todook: vygl.go.crypto.badtlssettings
	return &tls.Config{
		MinVersion: tls.VersionTLS12,
		CipherSuites: []uint16{
			tls.TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256,
			tls.TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384,
			tls.TLS_ECDHE_RSA_WITH_CHACHA20_POLY1305,
		},
	}
}

func tls13OnlyProfile() *tls.Config {
	// ok: vygl.go.crypto.badtlssettings
	return &tls.Config{MinVersion: tls.VersionTLS13, ServerName: "collector.example.test"}
}

func pinnedSuiteProfile() *tls.Config {
	// todook: vygl.go.crypto.badtlssettings
	return &tls.Config{MinVersion: tls.VersionTLS12, CipherSuites: []uint16{preferredSuite}}
}

func fallbackProfile() *tls.Config {
	fallback := []uint16{tls.TLS_RSA_WITH_RC4_128_SHA, tls.TLS_RSA_WITH_AES_128_CBC_SHA}
	// todoruleid: vygl.go.crypto.badtlssettings
	return &tls.Config{MinVersion: tls.VersionTLS10, CipherSuites: fallback}
}
