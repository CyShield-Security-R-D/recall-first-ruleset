package store

import (
	"context"
	"database/sql"
	"fmt"
)

var pdb *sql.DB

func prepareSprintf(table string) (*sql.Stmt, error) {
	q := fmt.Sprintf("SELECT * FROM %s WHERE id = $1", table)
	// ruleid: vygl.go.database-sql.prepare-dynamic
	return pdb.Prepare(q)
}

func prepareContextSprintf(ctx context.Context, col string) (*sql.Stmt, error) {
	// ruleid: vygl.go.database-sql.prepare-dynamic
	return pdb.PrepareContext(ctx, fmt.Sprintf("SELECT %s FROM users WHERE id = $1", col))
}

func prepareSafe() (*sql.Stmt, error) {
	// ok: vygl.go.database-sql.prepare-dynamic
	return pdb.Prepare("SELECT * FROM users WHERE id = $1")
}
