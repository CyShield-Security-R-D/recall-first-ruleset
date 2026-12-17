package store

import (
	"context"
	"database/sql"
	"fmt"
	"html"
	"strconv"
	"strings"
)

var db *sql.DB

func lookupByName(name string) (*sql.Rows, error) {
	query := fmt.Sprintf("SELECT id, email FROM users WHERE name = '%s'", name)
	// ruleid: vygl.go.database-sql.sprintf-query
	return db.Query(query)
}

func deleteByID(ctx context.Context, id string) error {
	// ruleid: vygl.go.database-sql.sprintf-query
	_, err := db.ExecContext(ctx, fmt.Sprintf("DELETE FROM accounts WHERE id = %s", id))
	return err
}

func countOrders(ctx context.Context, status string) *sql.Row {
	q := fmt.Sprintf("SELECT count(*) FROM orders WHERE status = '%s'", status)
	// ruleid: vygl.go.database-sql.sprintf-query
	return db.QueryRowContext(ctx, q)
}

func prepareByColumn(col string) (*sql.Stmt, error) {
	// ruleid: vygl.go.database-sql.sprintf-query
	return db.Prepare(fmt.Sprintf("SELECT %s FROM users WHERE active = true", col))
}

func txQuerySprintf(tx *sql.Tx, name string) (*sql.Rows, error) {
	// ruleid: vygl.go.database-sql.sprintf-query
	return tx.Query(fmt.Sprintf("SELECT * FROM products WHERE name = '%s'", name))
}

func connExecSprintf(ctx context.Context, conn *sql.Conn, id string) error {
	// ruleid: vygl.go.database-sql.sprintf-query
	_, err := conn.ExecContext(ctx, fmt.Sprintf("UPDATE accounts SET active=0 WHERE id=%s", id))
	return err
}

func lookupByNameSafe(name string) (*sql.Rows, error) {
	// ok: vygl.go.database-sql.sprintf-query
	return db.Query("SELECT id, email FROM users WHERE name = $1", name)
}

func deleteByIDSafe(ctx context.Context, id string) error {
	// ok: vygl.go.database-sql.sprintf-query
	_, err := db.ExecContext(ctx, "DELETE FROM accounts WHERE id = $1", id)
	return err
}

func sprintfPrepareConcat(ctx context.Context, col string) (*sql.Stmt, error) {
	// ruleid: vygl.go.database-sql.sprintf-query
	return db.PrepareContext(ctx, fmt.Sprintf("SELECT %s, email FROM users", col))
}

// The interpolated identifier went through a quoting helper: nothing injectable is left.
func quoteIdent(s string) string { return `"` + strings.ReplaceAll(s, `"`, `""`) + `"` }

func selectFromQuotedTable(runID string) (*sql.Rows, error) {
	table := quoteIdent(runID)
	q := fmt.Sprintf("SELECT * FROM %s WHERE done = false", table)
	// ok: vygl.go.database-sql.sprintf-query
	return db.Query(q)
}

// The same statement with the raw identifier is the injection.
func selectFromRawTable(runID string) (*sql.Rows, error) {
	q := fmt.Sprintf("SELECT * FROM %s WHERE done = false", runID)
	// ruleid: vygl.go.database-sql.sprintf-query
	return db.Query(q)
}

// Only an integer is formatted into the text.
func selectPage(limit int) (*sql.Rows, error) {
	q := fmt.Sprintf("SELECT id FROM events ORDER BY id LIMIT %d", limit)
	// ok: vygl.go.database-sql.sprintf-query
	return db.Query(q)
}

// A numeric string rendered by strconv cannot carry SQL.
func selectShard(shard int64) (*sql.Rows, error) {
	// ok: vygl.go.database-sql.sprintf-query
	return db.Query(fmt.Sprintf("SELECT id FROM events_%s", strconv.FormatInt(shard, 10)))
}

// HTML escaping is the wrong context for SQL: it is not accepted as a sanitizer.
func selectByHTMLEscapedName(name string) (*sql.Rows, error) {
	q := fmt.Sprintf("SELECT * FROM %s WHERE done = false", html.EscapeString(name))
	// ruleid: vygl.go.database-sql.sprintf-query
	return db.Query(q)
}

// The FORMAT is built from a variable; the only argument is a number.
func selectFormatConcat(name string) (*sql.Rows, error) {
	q := fmt.Sprintf("SELECT id FROM users WHERE name = '"+name+"' LIMIT %d", 10)
	// ruleid: vygl.go.database-sql.sprintf-query
	return db.Query(q)
}

// A format concatenated from constants with a numeric argument stays safe.
const fixtureUserCols = "id, email"

func selectFormatConst(limit int) (*sql.Rows, error) {
	q := fmt.Sprintf("SELECT "+fixtureUserCols+" FROM users LIMIT %d", limit)
	// ok: vygl.go.database-sql.sprintf-query
	return db.Query(q)
}

// An identifier quoted by the driver's own Sanitize() and kept in a variable is safe.
type quotedIdent []string

func (q quotedIdent) Sanitize() string { return `"` + strings.Join(q, `"."`) + `"` }

func selectFromSanitizedIdent(schema, table string) (*sql.Rows, error) {
	ident := quotedIdent{schema, table}.Sanitize()
	q := fmt.Sprintf("SELECT * FROM %s WHERE done = false", ident)
	// ok: vygl.go.database-sql.sprintf-query
	return db.Query(q)
}
