package store

import (
	"database/sql"
	"strings"
)

var bdb *sql.DB

func builderJoin(cols []string) (*sql.Rows, error) {
	query := "SELECT " + strings.Join(cols, ", ") + " FROM users"
	// ruleid: vygl.go.database-sql.builder-query
	return bdb.Query(query)
}

func builderAppend(name string) (*sql.Rows, error) {
	var sb strings.Builder
	sb.WriteString("SELECT * FROM users WHERE name = '")
	sb.WriteString(name)
	sb.WriteString("'")
	// ruleid: vygl.go.database-sql.builder-query
	return bdb.Query(sb.String())
}

func builderSafe(id string) (*sql.Rows, error) {
	// ok: vygl.go.database-sql.builder-query
	return bdb.Query("SELECT * FROM users WHERE id = $1", id)
}

// Same-shaped String method on a non-builder type: not dynamic SQL assembly.
type reportName struct{}

func (n reportName) String() string { return "weekly" }

func builderNamed(n reportName) (*sql.Rows, error) {
	// ok: vygl.go.database-sql.builder-query
	return bdb.Query("SELECT * FROM reports WHERE name = '" + n.String() + "'")
}
