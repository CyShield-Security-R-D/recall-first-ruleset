package store

import (
	"database/sql"
	"fmt"
	"net/http"
	"strconv"
)

var hdb *sql.DB

func handleLookup(w http.ResponseWriter, r *http.Request) {
	id := r.URL.Query().Get("id")
	// ruleid: vygl.go.database-sql.http-request-to-query
	rows, err := hdb.Query("SELECT * FROM users WHERE id = " + id)
	if err != nil {
		return
	}
	defer rows.Close()
}

func handleDelete(w http.ResponseWriter, r *http.Request) {
	name := r.FormValue("name")
	// ruleid: vygl.go.database-sql.http-request-to-query
	_, _ = hdb.Exec(fmt.Sprintf("DELETE FROM users WHERE name = '%s'", name))
}

func handleLookupSafe(w http.ResponseWriter, r *http.Request) {
	id := r.URL.Query().Get("id")
	// ok: vygl.go.database-sql.http-request-to-query
	rows, err := hdb.Query("SELECT * FROM users WHERE id = $1", id)
	if err != nil {
		return
	}
	defer rows.Close()
}

// Same-shaped FormValue method on a non-request config type: not an HTTP source.
type reportConfig struct{}

func (c *reportConfig) FormValue(k string) string { return k }

func runConfiguredReport(c *reportConfig) {
	name := c.FormValue("report")
	// ok: vygl.go.database-sql.http-request-to-query
	rows, _ := hdb.Query("SELECT * FROM reports WHERE name = '" + name + "'")
	_ = rows
}

// Numeric parse breaks the taint before the query.
func handleLookupByID(w http.ResponseWriter, r *http.Request) {
	id, _ := strconv.Atoi(r.URL.Query().Get("id"))
	// ok: vygl.go.database-sql.http-request-to-query
	rows, _ := hdb.Query("SELECT * FROM users WHERE id = " + strconv.Itoa(id))
	_ = rows
}
