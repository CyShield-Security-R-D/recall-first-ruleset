package service

import (
	"context"
	"database/sql"
	"fmt"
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
