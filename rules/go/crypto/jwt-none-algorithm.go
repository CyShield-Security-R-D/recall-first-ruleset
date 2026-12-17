package badge

import (
	"github.com/golang-jwt/jwt/v5"
)

func visitorBadge(name string) *jwt.Token {
	// ruleid: vygl.go.crypto.jwt-none-algorithm
	return jwt.NewWithClaims(jwt.SigningMethodNone, jwt.MapClaims{"visitor": name})
}

func emptyBadge() (string, error) {
	// ruleid: vygl.go.crypto.jwt-none-algorithm
	blank := jwt.New(jwt.SigningMethodNone)
	// ruleid: vygl.go.crypto.jwt-none-algorithm
	return blank.SignedString(jwt.UnsafeAllowNoneSignatureType)
}

func contractorBadge(company string) *jwt.Token {
	var alg jwt.SigningMethod
	alg = jwt.SigningMethodNone
	// ruleid: vygl.go.crypto.jwt-none-algorithm
	return jwt.NewWithClaims(alg, jwt.MapClaims{"company": company})
}

func staffBadge(staffID string, secret []byte) (string, error) {
	// ok: vygl.go.crypto.jwt-none-algorithm
	signed := jwt.NewWithClaims(jwt.SigningMethodHS256, jwt.MapClaims{"staff": staffID})
	// ok: vygl.go.crypto.jwt-none-algorithm
	return signed.SignedString(secret)
}

func partnerBadge(partner string) *jwt.Token {
	var alg jwt.SigningMethod
	alg = jwt.SigningMethodES256
	// ok: vygl.go.crypto.jwt-none-algorithm
	return jwt.NewWithClaims(alg, jwt.MapClaims{"partner": partner})
}
