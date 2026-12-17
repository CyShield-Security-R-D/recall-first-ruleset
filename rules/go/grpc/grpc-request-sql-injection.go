package service

import (
	"context"
	"database/sql"
	"fmt"

	toolspb "example.com/acme/gen/tools/v1"
)

type GetUserRequest struct {
	Id   string
	Name string
}

func (r *GetUserRequest) GetId() string   { return r.Id }
func (r *GetUserRequest) GetName() string { return r.Name }

type GetUserResponse struct{}

var db *sql.DB

func (s *server) GetUserByGetter(ctx context.Context, req *GetUserRequest) (*GetUserResponse, error) {
	id := req.GetId()
	// ruleid: vygl.go.grpc.grpc-request-sql-injection
	row := db.QueryRowContext(ctx, "SELECT * FROM users WHERE id = "+id)
	_ = row
	return &GetUserResponse{}, nil
}

func (s *server) GetUserByField(ctx context.Context, req *GetUserRequest) (*GetUserResponse, error) {
	// ruleid: vygl.go.grpc.grpc-request-sql-injection
	_, err := db.ExecContext(ctx, fmt.Sprintf("DELETE FROM users WHERE name = '%s'", req.Name))
	return &GetUserResponse{}, err
}

func (s *server) GetUserSafe(ctx context.Context, req *GetUserRequest) (*GetUserResponse, error) {
	// ok: vygl.go.grpc.grpc-request-sql-injection
	row := db.QueryRowContext(ctx, "SELECT * FROM users WHERE id = $1", req.GetId())
	_ = row
	return &GetUserResponse{}, nil
}

type server struct{}

// Not a gRPC handler: an ordinary service method with the same (ctx, *T) (*R, error) shape.
type ReportOptions struct{ Table string }

type reporter struct{}

func (r *reporter) Build(ctx context.Context, in *ReportOptions) (*GetUserResponse, error) {
	// ok: vygl.go.grpc.grpc-request-sql-injection
	_, err := db.ExecContext(ctx, "REFRESH MATERIALIZED VIEW "+in.Table)
	return &GetUserResponse{}, err
}

// Generated protobuf messages are referenced through their package (pb, xxxpb, xxxv1); the
// message name itself need not end in Request. No grpc import is needed in a handler file.
type toolsServer struct{ db *sql.DB }

func (s *toolsServer) Find(ctx context.Context, in *toolspb.Lookup) (*toolspb.Result, error) {
	// ruleid: vygl.go.grpc.grpc-request-sql-injection
	row := s.db.QueryRowContext(ctx, "SELECT * FROM users WHERE name = '"+in.GetName()+"'")
	_ = row
	return &toolspb.Result{}, nil
}
