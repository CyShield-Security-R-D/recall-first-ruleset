package server

import (
	"google.golang.org/grpc"
	"google.golang.org/grpc/reflection"
)

func registerReflection(s *grpc.Server) {
	// ruleid: vygl.go.grpc.grpc-reflection-registered
	reflection.Register(s)
}

func registerReflectionV1(s *grpc.Server) {
	// ruleid: vygl.go.grpc.grpc-reflection-registered
	reflection.RegisterV1(s)
}

func registerServicesOnly(s *grpc.Server) {
	// ok: vygl.go.grpc.grpc-reflection-registered
	grpc.NewServer()
	_ = s
}
