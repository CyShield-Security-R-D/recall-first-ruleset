package client

import (
	"os"

	"golang.org/x/oauth2"
	"google.golang.org/grpc/credentials"
	"google.golang.org/grpc/credentials/oauth"
)

func hardcodedToken() credentials.PerRPCCredentials {
	// ruleid: vygl.go.grpc.grpc-hardcoded-token-creds
	return oauth.NewOauthAccess(&oauth2.Token{AccessToken: "ya29.a0Afh6SMB-staticsecrettoken-value-1234567890"})
}

func tokenFromEnv() credentials.PerRPCCredentials {
	// ok: vygl.go.grpc.grpc-hardcoded-token-creds
	return oauth.NewOauthAccess(&oauth2.Token{AccessToken: os.Getenv("GRPC_ACCESS_TOKEN")})
}
