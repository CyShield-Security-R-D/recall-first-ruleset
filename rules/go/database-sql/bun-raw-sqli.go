package store

import (
	"context"
	"fmt"
	"strconv"

	"github.com/uptrace/bun"
)

type User struct {
	ID   int64
	Name string
}

func bunRawSprintf(ctx context.Context, db *bun.DB, name string) ([]User, error) {
	var users []User
	q := fmt.Sprintf("SELECT * FROM users WHERE name = '%s'", name)
	// ruleid: vygl.go.database-sql.bun-raw-sqli
	err := db.NewRaw(q).Scan(ctx, &users)
	return users, err
}

func bunExecSprintf(ctx context.Context, db *bun.DB, id string) error {
	// ruleid: vygl.go.database-sql.bun-raw-sqli
	_, err := db.Exec(ctx, fmt.Sprintf("DELETE FROM users WHERE id = %s", id))
	return err
}

func bunRawConcat(ctx context.Context, db *bun.DB, table string) ([]User, error) {
	var users []User
	// ruleid: vygl.go.database-sql.bun-raw-sqli
	err := db.NewRaw("SELECT * FROM " + table + " WHERE active = true").Scan(ctx, &users)
	return users, err
}

func bunQueryConcat(ctx context.Context, db *bun.DB, status string) error {
	// ruleid: vygl.go.database-sql.bun-raw-sqli
	_, err := db.Query(ctx, "SELECT id FROM orders WHERE status = '"+status+"'")
	return err
}

func bunRawSafe(ctx context.Context, db *bun.DB, name string) ([]User, error) {
	var users []User
	// ok: vygl.go.database-sql.bun-raw-sqli
	err := db.NewRaw("SELECT * FROM users WHERE name = ?", name).Scan(ctx, &users)
	return users, err
}

func bunExecSafe(ctx context.Context, db *bun.DB, id int64) error {
	// ok: vygl.go.database-sql.bun-raw-sqli
	_, err := db.Exec(ctx, "DELETE FROM users WHERE id = ?", id)
	return err
}

// Only a number rendered by strconv is formatted into the text: nothing injectable.
var fixturePageSize = 20

func bunRawSprintfNumeric(ctx context.Context, db *bun.DB, name string) ([]User, error) {
	var users []User
	q := fmt.Sprintf("SELECT * FROM users WHERE name = '%s'", strconv.Itoa(fixturePageSize))
	// ok: vygl.go.database-sql.bun-raw-sqli
	err := db.NewRaw(q).Scan(ctx, &users)
	return users, err
}
