package handlers

import (
	"fmt"
	"html"
	"io"
	"net/http"
	"strconv"
)

func greet(w http.ResponseWriter, r *http.Request) {
	name := r.URL.Query().Get("name")
	// ruleid: vygl.go.net-http.reflected-xss
	fmt.Fprintf(w, "<h1>Hello %s</h1>", name)
}

func echo(w http.ResponseWriter, r *http.Request) {
	msg := r.FormValue("msg")
	// ruleid: vygl.go.net-http.reflected-xss
	w.Write([]byte("<div>" + msg + "</div>"))
}

func banner(w http.ResponseWriter, r *http.Request) {
	ua := r.Header.Get("User-Agent")
	// ruleid: vygl.go.net-http.reflected-xss
	io.WriteString(w, "<p>"+ua+"</p>")
}

func pathReflect(w http.ResponseWriter, r *http.Request) {
	path := r.URL.Path
	// ruleid: vygl.go.net-http.reflected-xss
	fmt.Fprintf(w, "<p>%s</p>", path)
}

func pathValueReflect(w http.ResponseWriter, r *http.Request) {
	id := r.PathValue("id")
	// ruleid: vygl.go.net-http.reflected-xss
	w.Write([]byte("<span>" + id + "</span>"))
}

func cookieReflect(w http.ResponseWriter, r *http.Request) {
	c, _ := r.Cookie("session")
	// ruleid: vygl.go.net-http.reflected-xss
	io.WriteString(w, "<p>"+c.Value+"</p>")
}

func rawQueryReflect(w http.ResponseWriter, r *http.Request) {
	q := r.URL.RawQuery
	// ruleid: vygl.go.net-http.reflected-xss
	fmt.Fprintln(w, "<p>"+q+"</p>")
}

func refererReflect(w http.ResponseWriter, r *http.Request) {
	ref := r.Referer()
	// ruleid: vygl.go.net-http.reflected-xss
	fmt.Fprint(w, "<p>"+ref+"</p>")
}

func greetSafe(w http.ResponseWriter, r *http.Request) {
	name := html.EscapeString(r.URL.Query().Get("name"))
	// ok: vygl.go.net-http.reflected-xss
	fmt.Fprintf(w, "<h1>Hello %s</h1>", name)
}

// Same-shaped method on a non-request store type: not an HTTP source.
type profileStore struct{}

func (s *profileStore) FormValue(k string) string { return k }

func writeStoredProfile(w io.Writer, s *profileStore) {
	bio := s.FormValue("bio")
	// ok: vygl.go.net-http.reflected-xss
	io.WriteString(w, "<p>"+bio+"</p>")
}

// Numeric parse breaks the taint before the response write.
func greetByID(w http.ResponseWriter, r *http.Request) {
	id, _ := strconv.Atoi(r.URL.Query().Get("id"))
	// ok: vygl.go.net-http.reflected-xss
	fmt.Fprintf(w, "<p>user %d</p>", id)
}
