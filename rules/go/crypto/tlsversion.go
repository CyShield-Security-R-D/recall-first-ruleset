package billing

import (
	"crypto/tls"
	"net/http"
	"time"
)

// Clients used by the invoicing service to reach payment processors.

func legacyProcessorClient() *http.Client {
	tr := &http.Transport{
		TLSClientConfig: &tls.Config{
			ServerName: "pay.example.test",
			// ruleid: vygl.go.crypto.tlsversion
			MinVersion: tls.VersionTLS10,
		},
	}
	return &http.Client{Transport: tr, Timeout: 30 * time.Second}
}

func ledgerExportConfig() *tls.Config {
	var floor uint16
	floor = uint16(tls.VersionTLS11)
	return &tls.Config{
		ServerName: "ledger.example.test",
		// ruleid: vygl.go.crypto.tlsversion
		MinVersion: floor,
	}
}

func refundWebhookConfig() *tls.Config {
	compat := uint16(tls.VersionTLS10)
	// ruleid: vygl.go.crypto.tlsversion
	return &tls.Config{MinVersion: compat, ServerName: "hooks.example.test"}
}

func receiptMailerConfig() *tls.Config {
	return &tls.Config{
		ServerName: "smtp.example.test",
		// ruleid: vygl.go.crypto.tlsversion
		MaxVersion: tls.VersionTLS12,
	}
}

func modernProcessorConfig() *tls.Config {
	return &tls.Config{
		ServerName: "pay.example.test",
		// ok: vygl.go.crypto.tlsversion
		MinVersion: tls.VersionTLS13,
	}
}

func boundedProcessorConfig() *tls.Config {
	return &tls.Config{
		// ok: vygl.go.crypto.tlsversion
		MinVersion: tls.VersionTLS12,
		// ok: vygl.go.crypto.tlsversion
		MaxVersion: tls.VersionTLS13,
	}
}

func archiveUploaderConfig() *tls.Config {
	return &tls.Config{
		ServerName: "archive.example.test",
		// todoruleid: vygl.go.crypto.tlsversion
		MinVersion: tls.VersionSSL30,
	}
}

func reconciliationConfig() *tls.Config {
	cfg := &tls.Config{ServerName: "recon.example.test"}
	// todoruleid: vygl.go.crypto.tlsversion
	cfg.MinVersion = tls.VersionTLS10
	return cfg
}
