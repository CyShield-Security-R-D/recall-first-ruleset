package service

import (
	"context"
	"net/http"

	toolspb "example.com/acme/gen/tools/v1"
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

// Not a gRPC handler: an ordinary service method with the same (ctx, *T) (*R, error) shape.
type WebhookOptions struct{ URL string }

type notifier struct{}

func (n *notifier) Deliver(ctx context.Context, in *WebhookOptions) (*FetchResponse, error) {
	// ok: vygl.go.grpc.grpc-request-ssrf
	resp, err := http.Get(in.URL)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()
	return &FetchResponse{}, nil
}

// A cache lookup keyed by a request field is not an outbound request.
type lookupCache interface{ Get(key string) (string, bool) }

type cachedServer struct {
	cache  lookupCache
	client *http.Client
}

func (s *cachedServer) Lookup(ctx context.Context, req *FetchRequest) (*FetchResponse, error) {
	// ok: vygl.go.grpc.grpc-request-ssrf
	_, _ = s.cache.Get(req.GetUrl())
	return &FetchResponse{}, nil
}

// The same field passed to an HTTP client is.
func (s *cachedServer) Proxy(ctx context.Context, req *FetchRequest) (*FetchResponse, error) {
	// ruleid: vygl.go.grpc.grpc-request-ssrf
	resp, err := s.client.Get(req.GetUrl())
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()
	return &FetchResponse{}, nil
}

// Generated protobuf messages are referenced through their package (pb, xxxpb, xxxv1); the
// message name itself need not end in Request. No grpc import is needed in a handler file.
type toolsServer struct{ rc restyClient }

type restyClient interface{ R() restyRequest }
type restyRequest interface{ Get(url string) (any, error) }

func (s *toolsServer) Probe(ctx context.Context, in *toolspb.Target) (*toolspb.Result, error) {
	// ruleid: vygl.go.grpc.grpc-request-ssrf
	resp, err := http.Get(in.GetUrl())
	if err == nil {
		resp.Body.Close()
	}
	// A request-builder chain on an HTTP client (resty: client.R().Get(url)) is an outbound request.
	// ruleid: vygl.go.grpc.grpc-request-ssrf
	_, err = s.rc.R().Get(in.GetUrl())
	return &toolspb.Result{}, err
}
