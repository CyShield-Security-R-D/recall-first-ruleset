package store

import (
	"context"
	"database/sql"
)

var cdb *sql.DB

func searchProducts(term string) (*sql.Rows, error) {
	// ruleid: vygl.go.database-sql.concat-query
	return cdb.Query("SELECT * FROM products WHERE title LIKE '%" + term + "%'")
}

func updateBalance(ctx context.Context, id string) error {
	// ruleid: vygl.go.database-sql.concat-query
	_, err := cdb.ExecContext(ctx, "UPDATE accounts SET balance = 0 WHERE id = "+id)
	return err
}

func findUser(name string) *sql.Row {
	// ruleid: vygl.go.database-sql.concat-query
	return cdb.QueryRow("SELECT id FROM users WHERE name = '" + name + "'")
}

func prepareDynamic(table string) (*sql.Stmt, error) {
	// ruleid: vygl.go.database-sql.concat-query
	return cdb.Prepare("SELECT * FROM " + table + " WHERE id = $1")
}

func txExec(ctx context.Context, tx *sql.Tx, id string) error {
	// ruleid: vygl.go.database-sql.concat-query
	_, err := tx.ExecContext(ctx, "DELETE FROM orders WHERE id = "+id)
	return err
}

func txQueryRow(tx *sql.Tx, name string) *sql.Row {
	// ruleid: vygl.go.database-sql.concat-query
	return tx.QueryRow("SELECT id FROM users WHERE name = '" + name + "'")
}

func connQueryCtx(ctx context.Context, conn *sql.Conn, id string) (*sql.Rows, error) {
	// ruleid: vygl.go.database-sql.concat-query
	return conn.QueryContext(ctx, "SELECT * FROM orders WHERE user_id = "+id)
}

func searchProductsSafe(term string) (*sql.Rows, error) {
	// ok: vygl.go.database-sql.concat-query
	return cdb.Query("SELECT * FROM products WHERE title LIKE $1", "%"+term+"%")
}

func staticQuery() (*sql.Rows, error) {
	// ok: vygl.go.database-sql.concat-query
	return cdb.Query("SELECT * FROM products WHERE " + "active = true")
}

func txSafe(ctx context.Context, tx *sql.Tx, id string) error {
	// ok: vygl.go.database-sql.concat-query
	_, err := tx.ExecContext(ctx, "DELETE FROM orders WHERE id = $1", id)
	return err
}
