package store

import (
	"context"
	"fmt"
	"strconv"

	"github.com/jmoiron/sqlx"
)

type Person struct {
	ID   int
	Name string
}

func sqlxGetSprintf(db *sqlx.DB, id string) error {
	var p Person
	q := fmt.Sprintf("SELECT * FROM people WHERE id = %s", id)
	// ruleid: vygl.go.database-sql.sqlx-sprintf
	return db.Get(&p, q)
}

func sqlxSelectSprintf(ctx context.Context, db *sqlx.DB, name string) error {
	var p []Person
	// ruleid: vygl.go.database-sql.sqlx-sprintf
	return db.SelectContext(ctx, &p, fmt.Sprintf("SELECT * FROM people WHERE name = '%s'", name))
}

func sqlxMustExecSprintf(db *sqlx.DB, role string) {
	// ruleid: vygl.go.database-sql.sqlx-sprintf
	db.MustExec(fmt.Sprintf("DELETE FROM people WHERE role = '%s'", role))
}

func sqlxNamedQuerySprintf(db *sqlx.DB, table string) error {
	// ruleid: vygl.go.database-sql.sqlx-sprintf
	_, err := db.NamedQuery(fmt.Sprintf("SELECT * FROM %s WHERE :id = id", table), map[string]interface{}{"id": 1})
	return err
}

func sqlxRebindSprintf(db *sqlx.DB, col string) string {
	// ruleid: vygl.go.database-sql.sqlx-sprintf
	return db.Rebind(fmt.Sprintf("SELECT %s FROM users WHERE id = ?", col))
}

func sqlxTxExecSprintf(ctx context.Context, tx *sqlx.Tx, status string) error {
	// ruleid: vygl.go.database-sql.sqlx-sprintf
	_, err := tx.ExecContext(ctx, fmt.Sprintf("UPDATE orders SET status='%s' WHERE id=1", status))
	return err
}

func sqlxGetSafe(db *sqlx.DB, id string) error {
	var p Person
	// ok: vygl.go.database-sql.sqlx-sprintf
	return db.Get(&p, "SELECT * FROM people WHERE id = ?", id)
}

func sqlxMustExecSafe(db *sqlx.DB, role string) {
	// ok: vygl.go.database-sql.sqlx-sprintf
	db.MustExec("DELETE FROM people WHERE role = ?", role)
}

// Only a number rendered by strconv is formatted into the text: nothing injectable.
var fixturePageSize = 20

func sqlxGetSprintfNumeric(db *sqlx.DB, id string) error {
	var p Person
	q := fmt.Sprintf("SELECT * FROM people WHERE id = %s", strconv.Itoa(fixturePageSize))
	// ok: vygl.go.database-sql.sqlx-sprintf
	return db.Get(&p, q)
}

// The FORMAT is built from a variable; the only argument is a number.
func sqlxFormatConcat(db *sqlx.DB, name string) error {
	var p Person
	q := fmt.Sprintf("SELECT * FROM people WHERE name = '"+name+"' LIMIT %d", 1)
	// ruleid: vygl.go.database-sql.sqlx-sprintf
	return db.Get(&p, q)
}

// A format concatenated from constants with a numeric argument stays safe.
const fixturePeopleCols = "id, name"

func sqlxFormatConst(db *sqlx.DB, limit int) error {
	var p Person
	q := fmt.Sprintf("SELECT "+fixturePeopleCols+" FROM people LIMIT %d", limit)
	// ok: vygl.go.database-sql.sqlx-sprintf
	return db.Get(&p, q)
}
