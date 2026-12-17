package client

import (
	"crypto/tls"

	"google.golang.org/grpc"
	"google.golang.org/grpc/credentials"
)

func dialSkipVerifyInline() (*grpc.ClientConn, error) {
	// ruleid: vygl.go.grpc.grpc-tls-skip-verify
	creds := credentials.NewTLS(&tls.Config{InsecureSkipVerify: true})
	return grpc.Dial("api.internal:50051", grpc.WithTransportCredentials(creds))
}

func dialSkipVerifyVar() (*grpc.ClientConn, error) {
	cfg := &tls.Config{InsecureSkipVerify: true}
	// ruleid: vygl.go.grpc.grpc-tls-skip-verify
	creds := credentials.NewTLS(cfg)
	return grpc.Dial("api.internal:50051", grpc.WithTransportCredentials(creds))
}

func dialVerify() (*grpc.ClientConn, error) {
	// ok: vygl.go.grpc.grpc-tls-skip-verify
	creds := credentials.NewTLS(&tls.Config{MinVersion: tls.VersionTLS13})
	return grpc.Dial("api.internal:50051", grpc.WithTransportCredentials(creds))
}
