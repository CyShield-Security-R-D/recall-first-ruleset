package tokens

import (
	"os"
	"time"

	"github.com/golang-jwt/jwt/v5"
)

func issueInvite(email string) (string, error) {
	invite := jwt.NewWithClaims(jwt.SigningMethodHS256, jwt.MapClaims{"email": email})
	// ruleid: vygl.go.crypto.hardcoded-jwt-key
	return invite.SignedString([]byte("inv1te-s1gning-phrase"))
}

func issueDeviceToken(deviceID string) (string, error) {
	t := jwt.New(jwt.SigningMethodHS384)
	// ruleid: vygl.go.crypto.hardcoded-jwt-key
	return t.SignedString("device-fleet-shared-key")
}

func issueRefresh(account int64) (string, error) {
	var hmacKey []byte
	hmacKey = []byte("r3fresh-token-hmac-material")
	claims := jwt.MapClaims{"acct": account, "exp": time.Now().Add(72 * time.Hour).Unix()}
	refresh := jwt.NewWithClaims(jwt.SigningMethodHS512, claims)
	// ruleid: vygl.go.crypto.hardcoded-jwt-key
	return refresh.SignedString(hmacKey)
}

func issueFromEnvironment(account int64) (string, error) {
	material := []byte(os.Getenv("TOKEN_HMAC_KEY"))
	access := jwt.NewWithClaims(jwt.SigningMethodHS256, jwt.MapClaims{"acct": account})
	// ok: vygl.go.crypto.hardcoded-jwt-key
	return access.SignedString(material)
}

type keyring interface {
	Current() []byte
}

func issueFromKeyring(ring keyring, account int64) (string, error) {
	access := jwt.NewWithClaims(jwt.SigningMethodHS256, jwt.MapClaims{"acct": account})
	// ok: vygl.go.crypto.hardcoded-jwt-key
	return access.SignedString(ring.Current())
}
