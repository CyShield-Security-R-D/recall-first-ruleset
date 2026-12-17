package service

import (
	"context"
	"os"
	"os/exec"
	"syscall"
)

type PingRequest struct {
	Host    string
	Command string
	Tool    string
}

func (r *PingRequest) GetHost() string    { return r.Host }
func (r *PingRequest) GetCommand() string { return r.Command }
func (r *PingRequest) GetTool() string    { return r.Tool }

type PingResponse struct{}

type pingServer struct{}

func (s *pingServer) PingShell(ctx context.Context, req *PingRequest) (*PingResponse, error) {
	host := req.GetHost()
	// ruleid: vygl.go.grpc.grpc-request-command-injection
	cmd := exec.Command("sh", "-c", "ping -c1 "+host)
	_ = cmd.Run()
	return &PingResponse{}, nil
}

func (s *pingServer) PingField(ctx context.Context, req *PingRequest) (*PingResponse, error) {
	// ruleid: vygl.go.grpc.grpc-request-command-injection
	cmd := exec.CommandContext(ctx, req.Host)
	_ = cmd.Run()
	return &PingResponse{}, nil
}

func (s *pingServer) RunCommand(ctx context.Context, req *PingRequest) (*PingResponse, error) {
	command := req.GetCommand()
	// ruleid: vygl.go.grpc.grpc-request-command-injection
	out, _ := exec.Command("bash", "-c", command).Output()
	_ = out
	return &PingResponse{}, nil
}

func (s *pingServer) LookupTool(ctx context.Context, req *PingRequest) (*PingResponse, error) {
	tool := req.GetTool()
	// ruleid: vygl.go.grpc.grpc-request-command-injection
	path, _ := exec.LookPath(tool)
	_ = path
	return &PingResponse{}, nil
}

func (s *pingServer) SyscallSpawn(ctx context.Context, req *PingRequest) (*PingResponse, error) {
	prog := req.GetCommand()
	// ruleid: vygl.go.grpc.grpc-request-command-injection
	err := syscall.Exec(prog, []string{prog}, os.Environ())
	return &PingResponse{}, err
}

func (s *pingServer) StartProc(ctx context.Context, req *PingRequest) (*PingResponse, error) {
	prog := req.GetTool()
	// ruleid: vygl.go.grpc.grpc-request-command-injection
	_, err := os.StartProcess(prog, []string{prog}, &os.ProcAttr{})
	return &PingResponse{}, err
}

func (s *pingServer) PingSafe(ctx context.Context, req *PingRequest) (*PingResponse, error) {
	// ok: vygl.go.grpc.grpc-request-command-injection
	cmd := exec.CommandContext(ctx, "ping", "-c1", "localhost")
	_ = cmd.Run()
	_ = req
	return &PingResponse{}, nil
}
