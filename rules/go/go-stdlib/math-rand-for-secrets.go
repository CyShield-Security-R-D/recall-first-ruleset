package main

import (
	crand "crypto/rand"
	"fmt"
	"math/big"
	"math/rand"
)

const charset = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"

func generateSessionToken(n int) string {
	b := make([]byte, n)
	for i := range b {
		// ruleid: vygl.go.go-stdlib.math-rand-for-secrets
		b[i] = charset[rand.Intn(len(charset))]
	}
	return string(b)
}

func newAPIKey() uint64 {
	// ruleid: vygl.go.go-stdlib.math-rand-for-secrets
	return rand.Uint64()
}

// Safe: a non-security value (UI jitter) generated with math/rand is fine.
func randomBackoffMillis() int {
	// ok: vygl.go.go-stdlib.math-rand-for-secrets
	return rand.Intn(1000)
}

// Safe: secrets generated with crypto/rand draw from the OS CSPRNG.
func secureToken() string {
	max := big.NewInt(1 << 62)
	// ok: vygl.go.go-stdlib.math-rand-for-secrets
	v, _ := crand.Int(crand.Reader, max)
	return fmt.Sprintf("%x", v)
}
