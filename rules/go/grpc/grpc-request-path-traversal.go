package service

import (
	"context"
	"html/template"
	"io/ioutil"
	"os"
	"path/filepath"
)

type DownloadRequest struct {
	Path string
	Name string
	Dest string
	Dir  string
}

func (r *DownloadRequest) GetPath() string { return r.Path }
func (r *DownloadRequest) GetName() string { return r.Name }
func (r *DownloadRequest) GetDest() string { return r.Dest }

type DownloadResponse struct {
	Data []byte
}

type fileServer struct{}

func (s *fileServer) DownloadGetter(ctx context.Context, req *DownloadRequest) (*DownloadResponse, error) {
	p := req.GetPath()
	// ruleid: vygl.go.grpc.grpc-request-path-traversal
	data, err := os.ReadFile(p)
	return &DownloadResponse{Data: data}, err
}

func (s *fileServer) OpenField(ctx context.Context, req *DownloadRequest) (*DownloadResponse, error) {
	// ruleid: vygl.go.grpc.grpc-request-path-traversal
	f, err := os.Open(req.Name)
	if err != nil {
		return nil, err
	}
	defer f.Close()
	return &DownloadResponse{}, nil
}

func (s *fileServer) WriteFile(ctx context.Context, req *DownloadRequest) (*DownloadResponse, error) {
	dest := req.GetDest()
	// ruleid: vygl.go.grpc.grpc-request-path-traversal
	err := os.WriteFile("/var/uploads/"+dest, []byte("x"), 0644)
	return &DownloadResponse{}, err
}

func (s *fileServer) CreateFile(ctx context.Context, req *DownloadRequest) (*DownloadResponse, error) {
	dest := req.GetDest()
	// ruleid: vygl.go.grpc.grpc-request-path-traversal
	f, err := os.Create("/var/uploads/" + dest)
	if f != nil {
		f.Close()
	}
	return &DownloadResponse{}, err
}

func (s *fileServer) MkdirRequest(ctx context.Context, req *DownloadRequest) (*DownloadResponse, error) {
	// ruleid: vygl.go.grpc.grpc-request-path-traversal
	err := os.Mkdir("/var/data/"+req.Dir, 0755)
	return &DownloadResponse{}, err
}

func (s *fileServer) StatRequest(ctx context.Context, req *DownloadRequest) (*DownloadResponse, error) {
	p := req.GetPath()
	// ruleid: vygl.go.grpc.grpc-request-path-traversal
	_, err := os.Stat("/var/data/" + p)
	return &DownloadResponse{}, err
}

func (s *fileServer) RemoveRequest(ctx context.Context, req *DownloadRequest) (*DownloadResponse, error) {
	p := req.GetPath()
	// ruleid: vygl.go.grpc.grpc-request-path-traversal
	err := os.Remove("/var/data/" + p)
	return &DownloadResponse{}, err
}

func (s *fileServer) IoutilReadRequest(ctx context.Context, req *DownloadRequest) (*DownloadResponse, error) {
	p := req.GetPath()
	// ruleid: vygl.go.grpc.grpc-request-path-traversal
	data, err := ioutil.ReadFile("/srv/" + p)
	return &DownloadResponse{Data: data}, err
}

func (s *fileServer) TemplateRequest(ctx context.Context, req *DownloadRequest) (*DownloadResponse, error) {
	p := req.GetPath()
	// ruleid: vygl.go.grpc.grpc-request-path-traversal
	tmpl, _ := template.ParseFiles("/templates/" + p)
	_ = tmpl
	return &DownloadResponse{}, nil
}

func (s *fileServer) DownloadSafe(ctx context.Context, req *DownloadRequest) (*DownloadResponse, error) {
	base := "/srv/files"
	clean := filepath.Join(base, filepath.Base("report.txt"))
	// ok: vygl.go.grpc.grpc-request-path-traversal
	data, err := os.ReadFile(clean)
	_ = req
	return &DownloadResponse{Data: data}, err
}
