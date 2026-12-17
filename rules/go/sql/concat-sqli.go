// License: Apache 2.0 (c) gosec
// Modified for vygl-rules: test annotations and test code changed.
// source: https://github.com/securego/gosec/blob/master/testutils/source.go
// hash: bfb0f42

package main

import (
	"context"
	"database/sql"
	"fmt"
	"strings"
)

func dbUnsafe(tainted string) {
	db, err := sql.Open("sqlite3", ":memory:")
	if err != nil {
		panic(err)
	}

	ctx := context.Background()

	unsafe1 := "select * from foo where bar = '" + tainted + "'"
	unsafe2 := "select * from foo where id = " + tainted
	unsafe3 := fmt.Sprintf("select * from foo where bar = %q", tainted)

	unsafe4 := strings.Builder{}
	unsafe4.WriteString("select * from foo where bar = ")
	unsafe4.WriteString(tainted)

	// ruleid:vygl.go.sql.concat-sqli
	db.Exec(unsafe1)
	// ruleid:vygl.go.sql.concat-sqli
	db.Exec(unsafe2)
	// ruleid:vygl.go.sql.concat-sqli
	db.Exec(unsafe3)
	// ruleid:vygl.go.sql.concat-sqli
	db.Exec(unsafe4.String())

	// ruleid:vygl.go.sql.concat-sqli
	db.Exec("SELECT * FROM foo WHERE bar = '" + tainted + "'")
	// ruleid:vygl.go.sql.concat-sqli
	db.ExecContext(ctx, "INSERT INTO foo VALUES('"+tainted+"')")
	// ruleid:vygl.go.sql.concat-sqli
	db.Query("UPDATE foo SET bar = '" + tainted + "' WHERE id = 100")
	// ruleid:vygl.go.sql.concat-sqli
	db.QueryContext(ctx, "select * from foo where bar = '"+tainted+"'")
	// ruleid:vygl.go.sql.concat-sqli
	db.QueryRow("insert into foo values('" + tainted + "')")
	// ruleid:vygl.go.sql.concat-sqli
	db.QueryRowContext(ctx, "update foo set bar = '"+tainted+"' where id = 100")
}

func dbSafe(tainted string) {
	db, err := sql.Open("sqlite3", ":memory:")
	if err != nil {
		panic(err)
	}

	ctx := context.Background()

	safe1 := "select * from foo where bar = '" + "safe" + "'"
	safe2 := "select * from foo where id = " + "safe"
	safe3 := fmt.Sprintf("select * from foo where bar = %q", "safe")

	// ok:vygl.go.sql.concat-sqli
	db.Exec(safe1)
	// ok:vygl.go.sql.concat-sqli
	db.Exec(safe2)
	// ok:vygl.go.sql.concat-sqli
	db.Exec(safe3)

	// ok:vygl.go.sql.concat-sqli
	db.Exec("SELECT * FROM foo WHERE bar = '" + "safe" + "'")
	// ok:vygl.go.sql.concat-sqli
	db.ExecContext(ctx, "INSERT INTO foo VALUES('"+"safe"+"')")
	// ok:vygl.go.sql.concat-sqli
	db.Query("UPDATE foo SET bar = '" + "safe" + "' WHERE id = 100")
	// ok:vygl.go.sql.concat-sqli
	db.QueryContext(ctx, "select * from foo where bar = '"+"safe"+"'")
	// ok:vygl.go.sql.concat-sqli
	db.QueryRow("insert into foo values('" + "safe" + "')")
	// ok:vygl.go.sql.concat-sqli
	db.QueryRowContext(ctx, "update foo set bar = '"+"safe"+"' where id = 100")
}

func dbSafe2(tainted string) {
	db, err := sql.Open("sqlite3", ":memory:")
	if err != nil {
		panic(err)
	}

	ctx := context.Background()

	safe1 := "select * from foo where bar = ?"
	safe2 := "select * from foo where bar is $1 and baz = $2"

	// ok:vygl.go.sql.concat-sqli
	db.Exec(safe1, tainted)
	// ok:vygl.go.sql.concat-sqli
	db.Exec(safe2, true, tainted)

	// ok:vygl.go.sql.concat-sqli
	db.Exec("SELECT * FROM foo WHERE bar = ?", tainted)
	// ok:vygl.go.sql.concat-sqli
	db.ExecContext(ctx, "INSERT INTO foo VALUES(?)", tainted)
	// ok:vygl.go.sql.concat-sqli
	db.Query("UPDATE foo SET bar = ? WHERE id = 100", tainted)
	// ok:vygl.go.sql.concat-sqli
	db.QueryContext(ctx, "select * from foo where bar = ?", tainted)
	// ok:vygl.go.sql.concat-sqli
	db.QueryRow("insert into foo values(?)", tainted)
	// ok:vygl.go.sql.concat-sqli
	db.QueryRowContext(ctx, "update foo set bar = $2 and id = $1", "baz", tainted)
}

// False-positive reported by customer (see gitlab-org/gitlab#451108).
func safeIssue_451108(ctx context.Context, val string) error {
	if err := somepkg.validate(val); err != nil {
		return &somepkg.Error{Message: err.Error()}
	}

	if !updateAllowed(somepkg.Status) {
		// ok:vygl.go.sql.concat-sqli
		return &somepkg.Error{Message: fmt.Sprintf("update is not permitted: %v", somepkg.Status)}
	}

	return nil
}

const createEventsStmt = `CREATE TABLE IF NOT EXISTS events (id BIGINT, body TEXT)`

// The connection is opened from a formatted DSN, the statement itself is a constant:
// a formatted receiver is not a formatted query.
func migrate(ctx context.Context, host string, port int) error {
	db, err := sql.Open("clickhouse", fmt.Sprintf("tcp://%s:%d", host, port))
	if err != nil {
		return err
	}
	// ok:vygl.go.sql.concat-sqli
	_, err = db.ExecContext(ctx, createEventsStmt)
	return err
}

func quoteTableName(s string) string {
	return `"` + strings.ReplaceAll(s, `"`, `""`) + `"`
}

// The interpolated identifier went through a quoting helper.
func createRunTable(db *sql.DB, runID string) error {
	table := quoteTableName(runID)
	stmt := fmt.Sprintf("CREATE TABLE IF NOT EXISTS %s (id BIGINT)", table)
	// ok:vygl.go.sql.concat-sqli
	_, err := db.Exec(stmt)
	return err
}

// The same statement with the raw identifier is still reported.
func createRunTableRaw(db *sql.DB, runID string) error {
	stmt := fmt.Sprintf("CREATE TABLE IF NOT EXISTS %s (id BIGINT)", runID)
	// ruleid:vygl.go.sql.concat-sqli
	_, err := db.Exec(stmt)
	return err
}

// Only an integer is formatted into the text.
func recentEvents(db *sql.DB, days int) (*sql.Rows, error) {
	q := fmt.Sprintf("SELECT id FROM events WHERE ts > now() - INTERVAL %d DAY", days)
	// ok:vygl.go.sql.concat-sqli
	return db.Query(q)
}
