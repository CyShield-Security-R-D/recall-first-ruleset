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

// Credentials are appended to an option slice that is then spread into NewServer.
func newServerFromOptions(certFile, keyFile string) (*grpc.Server, error) {
	options := []grpc.ServerOption{grpc.MaxRecvMsgSize(4 << 20)}
	if certFile != "" {
		creds, err := credentials.NewServerTLSFromFile(certFile, keyFile)
		if err != nil {
			return nil, err
		}
		options = append(options, grpc.Creds(creds))
	}
	// ok: vygl.go.grpc.grpc-server-no-credentials
	return grpc.NewServer(options...), nil
}

func newServerFromLiteralOptions(creds credentials.TransportCredentials) *grpc.Server {
	opts := []grpc.ServerOption{grpc.Creds(creds), grpc.MaxRecvMsgSize(4 << 20)}
	// ok: vygl.go.grpc.grpc-server-no-credentials
	return grpc.NewServer(opts...)
}

// An option slice that never receives credentials is still plaintext.
func newServerFromBareOptions() *grpc.Server {
	opts := []grpc.ServerOption{grpc.MaxRecvMsgSize(4 << 20)}
	// ruleid: vygl.go.grpc.grpc-server-no-credentials
	return grpc.NewServer(opts...)
}
