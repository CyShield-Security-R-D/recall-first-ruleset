package inventoryclient

import (
	"context"
	"crypto/tls"

	"google.golang.org/grpc"
	"google.golang.org/grpc/credentials"
	"google.golang.org/grpc/credentials/insecure"
)

func connectLegacy(endpoint string) (*grpc.ClientConn, error) {
	// ruleid: vygl.go.grpc.grpc-client-insecure-dial
	return grpc.Dial(endpoint, grpc.WithInsecure(), grpc.WithBlock())
}

func connectWithDeadline(ctx context.Context, endpoint string) (*grpc.ClientConn, error) {
	// ruleid: vygl.go.grpc.grpc-client-insecure-dial
	return grpc.DialContext(ctx, endpoint, grpc.WithTransportCredentials(insecure.NewCredentials()))
}

func connectStock(endpoint string) (*grpc.ClientConn, error) {
	// ruleid: vygl.go.grpc.grpc-client-insecure-dial
	return grpc.NewClient(endpoint, grpc.WithUserAgent("stock-sync/2"), grpc.WithTransportCredentials(insecure.NewCredentials()))
}

func connectStockTLS(endpoint string) (*grpc.ClientConn, error) {
	cfg := &tls.Config{MinVersion: tls.VersionTLS13}
	// ok: vygl.go.grpc.grpc-client-insecure-dial
	return grpc.NewClient(endpoint, grpc.WithTransportCredentials(credentials.NewTLS(cfg)))
}

func connectWithBundle(ctx context.Context, endpoint, caFile string) (*grpc.ClientConn, error) {
	bundle, err := credentials.NewClientTLSFromFile(caFile, "")
	if err != nil {
		return nil, err
	}
	// ok: vygl.go.grpc.grpc-client-insecure-dial
	return grpc.DialContext(ctx, endpoint, grpc.WithTransportCredentials(bundle), grpc.WithBlock())
}
