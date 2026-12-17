package client

import (
	"crypto/tls"

	"google.golang.org/grpc"
	"google.golang.org/grpc/credentials"
	"google.golang.org/grpc/credentials/insecure"
	"google.golang.org/grpc/credentials/oauth"
)

func dialTokenOverInsecure(tok *oauth.TokenSource) (*grpc.ClientConn, error) {
	// ruleid: vygl.go.grpc.grpc-perrpc-creds-insecure
	return grpc.Dial("api.internal:50051",
		grpc.WithPerRPCCredentials(tok),
		grpc.WithInsecure(),
	)
}

func dialTokenOverInsecureCreds(tok *oauth.TokenSource) (*grpc.ClientConn, error) {
	// ruleid: vygl.go.grpc.grpc-perrpc-creds-insecure
	return grpc.Dial("api.internal:50051",
		grpc.WithTransportCredentials(insecure.NewCredentials()),
		grpc.WithPerRPCCredentials(tok),
	)
}

func dialTokenOverTLS(tok *oauth.TokenSource) (*grpc.ClientConn, error) {
	creds := credentials.NewTLS(&tls.Config{MinVersion: tls.VersionTLS13})
	// ok: vygl.go.grpc.grpc-perrpc-creds-insecure
	return grpc.Dial("api.internal:50051",
		grpc.WithPerRPCCredentials(tok),
		grpc.WithTransportCredentials(creds),
	)
}
