package client

import (
	"crypto/tls"

	"google.golang.org/grpc"
	"google.golang.org/grpc/credentials"
	"google.golang.org/grpc/credentials/insecure"
)

func dialDeprecated() (*grpc.ClientConn, error) {
	// ruleid: vygl.go.grpc.grpc-insecure-transport
	return grpc.Dial("api.internal:50051", grpc.WithInsecure())
}

func dialInsecureCreds() (*grpc.ClientConn, error) {
	// ruleid: vygl.go.grpc.grpc-insecure-transport
	return grpc.Dial("api.internal:50051", grpc.WithTransportCredentials(insecure.NewCredentials()))
}

func serverInsecureCreds() *grpc.Server {
	// ruleid: vygl.go.grpc.grpc-insecure-transport
	return grpc.NewServer(grpc.Creds(insecure.NewCredentials()))
}

func dialSecure() (*grpc.ClientConn, error) {
	creds := credentials.NewTLS(&tls.Config{MinVersion: tls.VersionTLS13})
	// ok: vygl.go.grpc.grpc-insecure-transport
	return grpc.Dial("api.internal:50051", grpc.WithTransportCredentials(creds))
}
