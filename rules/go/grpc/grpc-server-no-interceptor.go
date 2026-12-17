package server

import (
	"crypto/tls"

	"google.golang.org/grpc"
	"google.golang.org/grpc/credentials"
)

func serverNoInterceptor() *grpc.Server {
	// ruleid: vygl.go.grpc.grpc-server-no-interceptor
	return grpc.NewServer()
}

func serverCredsButNoInterceptor() *grpc.Server {
	creds := credentials.NewTLS(&tls.Config{MinVersion: tls.VersionTLS13})
	// ruleid: vygl.go.grpc.grpc-server-no-interceptor
	return grpc.NewServer(grpc.Creds(creds))
}

func serverWithAuthInterceptor(authUnary grpc.UnaryServerInterceptor) *grpc.Server {
	// ok: vygl.go.grpc.grpc-server-no-interceptor
	return grpc.NewServer(grpc.ChainUnaryInterceptor(authUnary))
}
