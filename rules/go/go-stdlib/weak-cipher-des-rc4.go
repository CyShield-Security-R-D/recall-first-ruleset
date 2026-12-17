package main

import (
	"crypto/aes"
	"crypto/des"
	"crypto/rc4"
)

func newDES(key []byte) {
	// ruleid: vygl.go.go-stdlib.weak-cipher-des-rc4
	block, _ := des.NewCipher(key)
	_ = block
}

func newTripleDES(key []byte) {
	// ruleid: vygl.go.go-stdlib.weak-cipher-des-rc4
	block, _ := des.NewTripleDESCipher(key)
	_ = block
}

func newRC4(key []byte) {
	// ruleid: vygl.go.go-stdlib.weak-cipher-des-rc4
	c, _ := rc4.NewCipher(key)
	_ = c
}

// Safe: AES is a strong, modern block cipher (use with GCM for AEAD).
func newAES(key []byte) {
	// ok: vygl.go.go-stdlib.weak-cipher-des-rc4
	block, _ := aes.NewCipher(key)
	_ = block
}
