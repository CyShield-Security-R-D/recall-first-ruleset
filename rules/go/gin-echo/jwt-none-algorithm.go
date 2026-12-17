package handlers

import (
	"fmt"

	"github.com/golang-jwt/jwt/v5"
)

var hmacKey = []byte("secret")

func parseTokenUnsafe(tokenString string) (*jwt.Token, error) {
	// ruleid: vygl.go.gin-echo.jwt-none-algorithm
	return jwt.Parse(tokenString, func(t *jwt.Token) (interface{}, error) {
		return hmacKey, nil
	})
}

func parseTokenSafe(tokenString string) (*jwt.Token, error) {
	// ok: vygl.go.gin-echo.jwt-none-algorithm
	return jwt.Parse(tokenString, func(t *jwt.Token) (interface{}, error) {
		if _, ok := t.Method.(*jwt.SigningMethodHMAC); !ok {
			return nil, fmt.Errorf("unexpected signing method: %v", t.Header["alg"])
		}
		return hmacKey, nil
	})
}
