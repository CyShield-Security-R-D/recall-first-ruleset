package digest

import (
	"crypto/hmac"
	"crypto/md5"
	"crypto/sha256"
	"crypto/sha512"
	"encoding/hex"
	"io"
)

func fingerprintPassword(pw string) string {
	// ruleid: vygl.go.crypto.weak-hash-md5
	raw := md5.Sum([]byte(pw))
	return hex.EncodeToString(raw[:])
}

func checksumStream(src io.Reader) ([]byte, error) {
	// ruleid: vygl.go.crypto.weak-hash-md5
	acc := md5.New()
	if _, err := io.Copy(acc, src); err != nil {
		return nil, err
	}
	return acc.Sum(nil), nil
}

func tagWebhook(secret, body []byte) []byte {
	// ruleid: vygl.go.crypto.weak-hash-md5
	mac := hmac.New(md5.New, secret)
	mac.Write(body)
	return mac.Sum(nil)
}

func fingerprintStrong(pw string) string {
	// ok: vygl.go.crypto.weak-hash-md5
	raw := sha256.Sum256([]byte(pw))
	return hex.EncodeToString(raw[:])
}

func tagWebhookStrong(secret, body []byte) []byte {
	// ok: vygl.go.crypto.weak-hash-md5
	mac := hmac.New(sha512.New, secret)
	mac.Write(body)
	return mac.Sum(nil)
}

func blockLen() int {
	// ok: vygl.go.crypto.weak-hash-md5
	return md5.BlockSize + md5.Size
}
