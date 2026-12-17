package probe

import (
	"context"
	"database/sql"
	"fmt"
	"net/http"
	"strings"
)

// MUST FIRE: handle opened locally, typed *sql.DB
func openLocal(w http.ResponseWriter, r *http.Request) {
	db, _ := sql.Open("postgres", "dsn")
	id := r.URL.Query().Get("id")
	// ruleid: vygl.go.sql.concat-sqli
	db.Query("SELECT * FROM u WHERE id = " + id)
}

// MUST FIRE: handle is an untyped struct field (declared in another file in real code)
type Repo struct{ conn dbConn }

type dbConn interface {
	Query(ctx context.Context, q string, args ...any) (*sql.Rows, error)
}

func (rp *Repo) List(r *http.Request) {
	name := r.URL.Query().Get("n")
	q := "SELECT * FROM u WHERE n = '" + name + "'"
	// ruleid: vygl.go.sql.concat-sqli
	rp.conn.Query(context.Background(), q)
}

// MUST FIRE: interface-typed parameter
func viaParam(d dbConn, r *http.Request) {
	q := fmt.Sprintf("SELECT * FROM u WHERE n = '%s'", r.URL.Query().Get("n"))
	// ruleid: vygl.go.sql.concat-sqli
	d.Query(context.Background(), q)
}

// MUST NOT FIRE: not a database handle
type cache struct{}

func (c *cache) Query(k string) string { return k }

func notADb(c *cache, r *http.Request) string {
	// ok: vygl.go.sql.concat-sqli
	return c.Query("k" + r.URL.Query().Get("id") + strings.TrimSpace(""))
}
