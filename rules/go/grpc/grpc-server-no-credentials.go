package server

import (
	"crypto/tls"

	"google.golang.org/grpc"
	"google.golang.org/grpc/credentials"
)

func newPlaintextServer() *grpc.Server {
	// ruleid: vygl.go.grpc.grpc-server-no-credentials
	return grpc.NewServer()
}

func newServerOnlyInterceptor(authInterceptor grpc.UnaryServerInterceptor) *grpc.Server {
	// ruleid: vygl.go.grpc.grpc-server-no-credentials
	return grpc.NewServer(grpc.UnaryInterceptor(authInterceptor))
}

func newTLSServer() *grpc.Server {
	creds := credentials.NewTLS(&tls.Config{MinVersion: tls.VersionTLS13})
	// ok: vygl.go.grpc.grpc-server-no-credentials
	return grpc.NewServer(grpc.Creds(creds))
}
