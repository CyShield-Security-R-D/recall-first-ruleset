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

// Labels that NAME a credential kind are not credentials.
type auditAction string

// ok: vygl.go.go-stdlib.hardcoded-credentials
var passwordMethod = "password"

// ok: vygl.go.go-stdlib.hardcoded-credentials
var actionPasswordChanged auditAction = "password_changed"

// ok: vygl.go.go-stdlib.hardcoded-credentials
var permUserResetPassword = "system.user.reset_password"

// The value is the NAME of an environment variable, read at runtime elsewhere.
// ok: vygl.go.go-stdlib.hardcoded-credentials
var envHMACSecret = "WORKER_HMAC_SECRET"

// User-facing message and format template.
func messages(user string) (string, string) {
	// ok: vygl.go.go-stdlib.hardcoded-credentials
	passwordHint := "Password must contain a digit"
	// ok: vygl.go.go-stdlib.hardcoded-credentials
	secretPathTemplate := "kv/data/%s/secret"
	return passwordHint, secretPathTemplate + user
}

// A real value with digits and symbols is still reported even in a var block.
// ruleid: vygl.go.go-stdlib.hardcoded-credentials
var adminPassword = "Winter2024!x"

// Hyphen-joined words can be a passphrase: still reported.
// ruleid: vygl.go.go-stdlib.hardcoded-credentials
var backupPassword = "correct-horse-battery-staple"

var _ = []any{backupPassword, passwordMethod, actionPasswordChanged, permUserResetPassword, envHMACSecret, adminPassword}

// A percent sign inside a real password is not a format verb.
// ruleid: vygl.go.go-stdlib.hardcoded-credentials
var dbPassword = "P%ssw0rd2024"

// A two-word phrase is a passphrase, not a user-facing sentence.
// ruleid: vygl.go.go-stdlib.hardcoded-credentials
var apiSecret = "hunter two"

var _ = []any{dbPassword, apiSecret}
