package server

import (
	"math"

	"google.golang.org/grpc"
)

func serverMaxInt32() *grpc.Server {
	// ruleid: vygl.go.grpc.grpc-unbounded-recv-msg-size
	return grpc.NewServer(grpc.MaxRecvMsgSize(math.MaxInt32))
}

func serverMaxInt64() *grpc.Server {
	// ruleid: vygl.go.grpc.grpc-unbounded-recv-msg-size
	return grpc.NewServer(grpc.MaxRecvMsgSize(math.MaxInt64))
}

func serverNegative() *grpc.Server {
	// ruleid: vygl.go.grpc.grpc-unbounded-recv-msg-size
	return grpc.NewServer(grpc.MaxRecvMsgSize(-1))
}

func serverBounded() *grpc.Server {
	// ok: vygl.go.grpc.grpc-unbounded-recv-msg-size
	return grpc.NewServer(grpc.MaxRecvMsgSize(4 * 1024 * 1024))
}
