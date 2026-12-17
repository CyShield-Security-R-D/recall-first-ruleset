package store

import (
	"fmt"
	"strconv"

	"github.com/go-pg/pg/v10"
)

type Product struct {
	ID   int64
	Name string
}

func gopgQuerySprintf(db *pg.DB, name string) ([]Product, error) {
	var products []Product
	q := fmt.Sprintf("SELECT * FROM products WHERE name = '%s'", name)
	// ruleid: vygl.go.database-sql.gopg-sqli
	_, err := db.Query(&products, q)
	return products, err
}

func gopgExecSprintf(db *pg.DB, id string) error {
	// ruleid: vygl.go.database-sql.gopg-sqli
	_, err := db.Exec(fmt.Sprintf("DELETE FROM products WHERE id = %s", id))
	return err
}

func gopgQueryConcat(db *pg.DB, table string) ([]Product, error) {
	var products []Product
	// ruleid: vygl.go.database-sql.gopg-sqli
	_, err := db.Query(&products, "SELECT * FROM "+table+" WHERE active = true")
	return products, err
}

func gopgExecConcat(db *pg.DB, status string) error {
	// ruleid: vygl.go.database-sql.gopg-sqli
	_, err := db.Exec("UPDATE orders SET processed = true WHERE status = '" + status + "'")
	return err
}

func gopgQuerySafe(db *pg.DB, name string) ([]Product, error) {
	var products []Product
	// ok: vygl.go.database-sql.gopg-sqli
	_, err := db.Query(&products, "SELECT * FROM products WHERE name = ?", name)
	return products, err
}

func gopgExecSafe(db *pg.DB, id int64) error {
	// ok: vygl.go.database-sql.gopg-sqli
	_, err := db.Exec("DELETE FROM products WHERE id = ?", id)
	return err
}

// Only a number rendered by strconv is formatted into the text: nothing injectable.
var fixturePageSize = 20

func gopgQuerySprintfNumeric(db *pg.DB, name string) ([]Product, error) {
	var products []Product
	q := fmt.Sprintf("SELECT * FROM products WHERE name = '%s'", strconv.Itoa(fixturePageSize))
	// ok: vygl.go.database-sql.gopg-sqli
	_, err := db.Query(&products, q)
	return products, err
}
