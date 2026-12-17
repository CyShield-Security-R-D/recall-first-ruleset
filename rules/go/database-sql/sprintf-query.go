package store

import (
	"context"
	"database/sql"
	"fmt"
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
