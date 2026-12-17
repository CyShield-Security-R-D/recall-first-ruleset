package main

import (
	"crypto/md5"
	"crypto/sha1"
	"crypto/sha256"
)

func fingerprintMD5(data []byte) [16]byte {
	// ruleid: vygl.go.go-stdlib.weak-hash-md5-sha1
	return md5.Sum(data)
}

func hashSHA1(data []byte) []byte {
	// ruleid: vygl.go.go-stdlib.weak-hash-md5-sha1
	h := sha1.New()
	h.Write(data)
	return h.Sum(nil)
}

// Safe: SHA-256 is a strong, collision-resistant hash.
func fingerprintSHA256(data []byte) [32]byte {
	// ok: vygl.go.go-stdlib.weak-hash-md5-sha1
	return sha256.Sum256(data)
}
