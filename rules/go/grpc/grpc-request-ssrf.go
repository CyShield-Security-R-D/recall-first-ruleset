package service

import (
	"context"
	"net/http"
)

type FetchRequest struct {
	Url      string
	Callback string
}

func (r *FetchRequest) GetUrl() string { return r.Url }

type FetchResponse struct{}

type fetchServer struct{}

func (s *fetchServer) FetchGetter(ctx context.Context, req *FetchRequest) (*FetchResponse, error) {
	u := req.GetUrl()
	// ruleid: vygl.go.grpc.grpc-request-ssrf
	resp, err := http.Get(u)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()
	return &FetchResponse{}, nil
}

func (s *fetchServer) FetchField(ctx context.Context, req *FetchRequest) (*FetchResponse, error) {
	// ruleid: vygl.go.grpc.grpc-request-ssrf
	r, err := http.NewRequestWithContext(ctx, http.MethodGet, req.Callback, nil)
	_ = r
	return &FetchResponse{}, err
}

func (s *fetchServer) FetchSafe(ctx context.Context, req *FetchRequest) (*FetchResponse, error) {
	// ok: vygl.go.grpc.grpc-request-ssrf
	resp, err := http.Get("https://api.internal/status")
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()
	_ = req
	return &FetchResponse{}, nil
}
