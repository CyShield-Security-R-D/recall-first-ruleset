package server

import (
	"math"

	"google.golang.org/grpc"
)

func serverUnboundedStreams() *grpc.Server {
	// ruleid: vygl.go.grpc.grpc-unbounded-concurrent-streams
	return grpc.NewServer(grpc.MaxConcurrentStreams(math.MaxUint32))
}

func serverHugeStreams() *grpc.Server {
	// ruleid: vygl.go.grpc.grpc-unbounded-concurrent-streams
	return grpc.NewServer(grpc.MaxConcurrentStreams(math.MaxUint16))
}

func serverBoundedStreams() *grpc.Server {
	// ok: vygl.go.grpc.grpc-unbounded-concurrent-streams
	return grpc.NewServer(grpc.MaxConcurrentStreams(256))
}
