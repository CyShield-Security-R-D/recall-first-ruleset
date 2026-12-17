package handlers

import (
	"net/http"

	"github.com/gomarkdown/markdown"
	"github.com/microcosm-cc/bluemonday"
	"github.com/russross/blackfriday/v2"
)

// blackfriday: user content rendered without sanitization

func renderMarkdown(w http.ResponseWriter, r *http.Request) {
	src := r.FormValue("content")
	// ruleid: vygl.go.net-http.markdown-xss
	out := blackfriday.Run([]byte(src))
	w.Header().Set("Content-Type", "text/html")
	w.Write(out)
}

func renderMarkdownCommon(w http.ResponseWriter, r *http.Request) {
	src := r.URL.Query().Get("md")
	// ruleid: vygl.go.net-http.markdown-xss
	out := blackfriday.MarkdownCommon([]byte(src))
	w.Header().Set("Content-Type", "text/html")
	w.Write(out)
}

func renderMarkdownBasic(w http.ResponseWriter, r *http.Request) {
	src := r.PostFormValue("md")
	// ruleid: vygl.go.net-http.markdown-xss
	out := blackfriday.MarkdownBasic([]byte(src))
	w.Header().Set("Content-Type", "text/html")
	w.Write(out)
}

// gomarkdown: user content rendered without sanitization

func renderGoMarkdown(w http.ResponseWriter, r *http.Request) {
	src := r.FormValue("content")
	// ruleid: vygl.go.net-http.markdown-xss
	out := markdown.ToHTML([]byte(src), nil, nil)
	w.Header().Set("Content-Type", "text/html")
	w.Write(out)
}

func renderGoMarkdownParse(w http.ResponseWriter, r *http.Request) {
	src := r.URL.Query().Get("post")
	// ruleid: vygl.go.net-http.markdown-xss
	doc := markdown.Parse([]byte(src), nil)
	out := markdown.Render(doc, nil)
	w.Header().Set("Content-Type", "text/html")
	w.Write(out)
}

// safe: static content only — no user-tainted source reaches the renderer

func renderStaticMarkdown(w http.ResponseWriter, r *http.Request) {
	// ok: vygl.go.net-http.markdown-xss
	out := blackfriday.Run([]byte("## Static\n\nHello World."))
	w.Header().Set("Content-Type", "text/html")
	w.Write(out)
}

func renderStaticGoMarkdown(w http.ResponseWriter, r *http.Request) {
	// ok: vygl.go.net-http.markdown-xss
	out := markdown.ToHTML([]byte("# Title\n\nBody."), nil, nil)
	w.Header().Set("Content-Type", "text/html")
	w.Write(out)
}

// safe: user input sanitized by bluemonday BEFORE markdown rendering
// (strips dangerous HTML from the Markdown source itself)

func renderMarkdownPreSanitized(w http.ResponseWriter, r *http.Request) {
	raw := r.FormValue("content")
	// ok: vygl.go.net-http.markdown-xss
	clean := bluemonday.StrictPolicy().Sanitize(raw)
	out := blackfriday.Run([]byte(clean))
	w.Header().Set("Content-Type", "text/html")
	w.Write(out)
}

// safe: same-shaped method on a non-request store type — not an HTTP source

type contentStore struct{}

func (s *contentStore) FormValue(k string) string { return "stored:" + k }

func renderFromStore(s *contentStore) []byte {
	src := s.FormValue("post")
	// ok: vygl.go.net-http.markdown-xss
	return blackfriday.Run([]byte(src))
}
