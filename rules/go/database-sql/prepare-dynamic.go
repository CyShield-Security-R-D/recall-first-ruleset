package store

import (
	"context"
	"database/sql"
	"fmt"
	"strconv"
	"strings"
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

// The interpolated identifier went through a quoting helper: nothing injectable is left.
func quoteIdent(s string) string { return `"` + strings.ReplaceAll(s, `"`, `""`) + `"` }

func selectFromQuotedTable(runID string) (*sql.Stmt, error) {
	table := quoteIdent(runID)
	q := fmt.Sprintf("SELECT * FROM %s WHERE done = false", table)
	// ok: vygl.go.database-sql.prepare-dynamic
	return pdb.Prepare(q)
}

// The same statement with the raw identifier is the injection.
func selectFromRawTable(runID string) (*sql.Stmt, error) {
	q := fmt.Sprintf("SELECT * FROM %s WHERE done = false", runID)
	// ruleid: vygl.go.database-sql.prepare-dynamic
	return pdb.Prepare(q)
}

// Only an integer is formatted into the text.
func selectPage(limit int) (*sql.Stmt, error) {
	q := fmt.Sprintf("SELECT id FROM events ORDER BY id LIMIT %d", limit)
	// ok: vygl.go.database-sql.prepare-dynamic
	return pdb.Prepare(q)
}

// A numeric string rendered by strconv cannot carry SQL.
func selectShard(shard int64) (*sql.Stmt, error) {
	// ok: vygl.go.database-sql.prepare-dynamic
	return pdb.Prepare(fmt.Sprintf("SELECT id FROM events_%s", strconv.FormatInt(shard, 10)))
}

// The FORMAT is built from a variable; the only argument is a number.
func prepareFormatConcat(table string) (*sql.Stmt, error) {
	q := fmt.Sprintf("SELECT * FROM "+table+" LIMIT %d", 10)
	// ruleid: vygl.go.database-sql.prepare-dynamic
	return pdb.Prepare(q)
}

// A format concatenated from constants with a numeric argument stays safe.
const fixturePrepCols = "id, email"

func prepareFormatConst(limit int) (*sql.Stmt, error) {
	q := fmt.Sprintf("SELECT "+fixturePrepCols+" FROM users LIMIT %d", limit)
	// ok: vygl.go.database-sql.prepare-dynamic
	return pdb.Prepare(q)
}
