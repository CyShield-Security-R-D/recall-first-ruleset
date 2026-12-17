package service

import (
	"context"
	"html/template"
	"io/ioutil"
	"os"
	"path/filepath"

	toolspb "example.com/acme/gen/tools/v1"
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

// Not a gRPC handler: an ordinary service method with the same (ctx, *T) (*R, error) shape.
type ExportOptions struct{ Target string }

type exporter struct{}

func (e *exporter) Export(ctx context.Context, in *ExportOptions) (*DownloadResponse, error) {
	// ok: vygl.go.grpc.grpc-request-path-traversal
	data, err := os.ReadFile(in.Target)
	return &DownloadResponse{Data: data}, err
}

// filepath.IsLocal rejects absolute names and parent traversal before the join.
func (s *fileServer) DownloadLocalOnly(ctx context.Context, req *DownloadRequest) (*DownloadResponse, error) {
	name := req.GetName()
	if !filepath.IsLocal(name) {
		return nil, os.ErrInvalid
	}
	// ok: vygl.go.grpc.grpc-request-path-traversal
	data, err := os.ReadFile(filepath.Join("/srv/blobs", name))
	return &DownloadResponse{Data: data}, err
}

// A named path validator in the if-with-init form rejects before the file access.
func ensureWithinRoot(root, p string) error { return nil }

func (s *fileServer) DownloadValidated(ctx context.Context, req *DownloadRequest) (*DownloadResponse, error) {
	name := req.GetName()
	if err := ensureWithinRoot("/srv/blobs", name); err != nil {
		return nil, err
	}
	// ok: vygl.go.grpc.grpc-request-path-traversal
	data, err := os.ReadFile(filepath.Join("/srv/blobs", name))
	return &DownloadResponse{Data: data}, err
}

// A negated boolean path validator that rejects is the commonest Go guard idiom.
func isValidFilePath(p string) bool { return false }

// Safe: rejected unless the path validator accepts the value.
func (s *fileServer) DownloadValidatedNegated(ctx context.Context, req *DownloadRequest) (*DownloadResponse, error) {
	name := req.GetName()
	if !isValidFilePath(name) {
		return nil, os.ErrInvalid
	}
	// ok: vygl.go.grpc.grpc-request-path-traversal
	data, err := os.ReadFile(filepath.Join("/srv/blobs", name))
	return &DownloadResponse{Data: data}, err
}

// A generic validator whose name says nothing about paths is not trusted.
func validate(v any) error { return nil }

// Tainted: struct/field validation does not constrain "../".
func (s *fileServer) DownloadValidatedGeneric(ctx context.Context, req *DownloadRequest) (*DownloadResponse, error) {
	name := req.GetName()
	if err := validate(name); err != nil {
		return nil, err
	}
	// ruleid: vygl.go.grpc.grpc-request-path-traversal
	data, err := os.ReadFile(filepath.Join("/srv/blobs", name))
	return &DownloadResponse{Data: data}, err
}

// Generated protobuf messages are referenced through their package (pb, xxxpb, xxxv1); the
// message name itself need not end in Request. No grpc import is needed in a handler file.
type toolsServer struct{}

func (s *toolsServer) Read(ctx context.Context, in *toolspb.Blob) (*toolspb.Result, error) {
	// ruleid: vygl.go.grpc.grpc-request-path-traversal
	data, err := os.ReadFile(in.GetName())
	return &toolspb.Result{Out: data}, err
}
