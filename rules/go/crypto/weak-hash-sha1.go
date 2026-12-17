package digest

import (
	"crypto/hmac"
	"crypto/sha1"
	"crypto/sha256"
	"crypto/sha512"
	"encoding/hex"
	"io"
)

func fingerprintPassword(pw string) string {
	// ruleid: vygl.go.crypto.weak-hash-sha1
	raw := sha1.Sum([]byte(pw))
	return hex.EncodeToString(raw[:])
}

func checksumStream(src io.Reader) ([]byte, error) {
	// ruleid: vygl.go.crypto.weak-hash-sha1
	acc := sha1.New()
	if _, err := io.Copy(acc, src); err != nil {
		return nil, err
	}
	return acc.Sum(nil), nil
}

func tagWebhook(secret, body []byte) []byte {
	// ruleid: vygl.go.crypto.weak-hash-sha1
	mac := hmac.New(sha1.New, secret)
	mac.Write(body)
	return mac.Sum(nil)
}

func fingerprintStrong(pw string) string {
	// ok: vygl.go.crypto.weak-hash-sha1
	raw := sha256.Sum256([]byte(pw))
	return hex.EncodeToString(raw[:])
}

func tagWebhookStrong(secret, body []byte) []byte {
	// ok: vygl.go.crypto.weak-hash-sha1
	mac := hmac.New(sha512.New, secret)
	mac.Write(body)
	return mac.Sum(nil)
}

func blockLen() int {
	// ok: vygl.go.crypto.weak-hash-sha1
	return sha1.BlockSize + sha1.Size
}
