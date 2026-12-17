package service

import (
	"context"

	"google.golang.org/grpc/metadata"
)

func authorizeByMetadataRole(ctx context.Context) bool {
	md, _ := metadata.FromIncomingContext(ctx)
	// ruleid: vygl.go.grpc.grpc-trust-metadata-authz
	roles := md.Get("role")
	for _, r := range roles {
		if r == "admin" {
			return true
		}
	}
	return false
}

func userFromMetadata(ctx context.Context) string {
	md, _ := metadata.FromIncomingContext(ctx)
	// ruleid: vygl.go.grpc.grpc-trust-metadata-authz
	uid := md.Get("x-user-id")
	if len(uid) == 0 {
		return ""
	}
	return uid[0]
}

func traceIDFromMetadata(ctx context.Context) string {
	md, _ := metadata.FromIncomingContext(ctx)
	// ok: vygl.go.grpc.grpc-trust-metadata-authz
	tid := md.Get("x-trace-id")
	if len(tid) == 0 {
		return ""
	}
	return tid[0]
}
