package main

import "os"

func connect() string {
	// ruleid: vygl.go.go-stdlib.hardcoded-credentials
	dbPassword := "S3cr3t-Prod-Pa55!"
	return dbPassword
}

func client() {
	// ruleid: vygl.go.go-stdlib.hardcoded-credentials
	apiKey := "sk_live_8f2c9a1b4d6e7f0a"
	_ = apiKey
}

// ruleid: vygl.go.go-stdlib.hardcoded-credentials
var clientSecret string = "abf83hf-9213-secret-value"

var _ = clientSecret

// Safe: credential loaded from the environment at runtime.
func connectSafe() string {
	// ok: vygl.go.go-stdlib.hardcoded-credentials
	dbPassword := os.Getenv("DB_PASSWORD")
	return dbPassword
}

// Safe: empty placeholder, not a real secret.
func placeholder() {
	// ok: vygl.go.go-stdlib.hardcoded-credentials
	apiKey := ""
	_ = apiKey
}
