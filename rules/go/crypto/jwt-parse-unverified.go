package authz

import (
	"errors"

	"github.com/golang-jwt/jwt/v5"
)

type tenantClaims struct {
	Tenant string `json:"tenant"`
	jwt.RegisteredClaims
}

func tenantFromBearer(raw string) (string, error) {
	var tc tenantClaims
	decoder := jwt.NewParser()
	// ruleid: vygl.go.crypto.jwt-parse-unverified
	_, _, err := decoder.ParseUnverified(raw, &tc)
	return tc.Tenant, err
}

func isOperator(raw string) bool {
	fields := jwt.MapClaims{}
	// ruleid: vygl.go.crypto.jwt-parse-unverified
	if _, _, err := new(jwt.Parser).ParseUnverified(raw, fields); err != nil {
		return false
	}
	return fields["role"] == "operator"
}

func tenantFromVerifiedBearer(raw string, pub interface{}) (string, error) {
	var tc tenantClaims
	decoder := jwt.NewParser(jwt.WithValidMethods([]string{"RS256"}))
	// ok: vygl.go.crypto.jwt-parse-unverified
	parsed, err := decoder.ParseWithClaims(raw, &tc, func(*jwt.Token) (interface{}, error) { return pub, nil })
	if err != nil || !parsed.Valid {
		return "", errors.New("token rejected")
	}
	return tc.Tenant, nil
}

func isVerifiedOperator(raw string, hmacKey []byte) bool {
	// ok: vygl.go.crypto.jwt-parse-unverified
	parsed, err := jwt.Parse(raw, func(*jwt.Token) (interface{}, error) { return hmacKey, nil })
	return err == nil && parsed.Valid
}
