package store

import (
	"fmt"
	"strconv"

	"xorm.io/xorm"
)

type Order struct {
	ID     int64
	Status string
}

func xormSQLSprintf(engine *xorm.Engine, status string) ([]Order, error) {
	var orders []Order
	// ruleid: vygl.go.database-sql.xorm-sqli
	err := engine.SQL(fmt.Sprintf("SELECT * FROM orders WHERE status = '%s'", status)).Find(&orders)
	return orders, err
}

func xormExecSprintf(engine *xorm.Engine, id string) error {
	// ruleid: vygl.go.database-sql.xorm-sqli
	_, err := engine.Exec(fmt.Sprintf("DELETE FROM users WHERE id = %s", id))
	return err
}

func xormQueryConcat(engine *xorm.Engine, table string) ([]map[string][]byte, error) {
	// ruleid: vygl.go.database-sql.xorm-sqli
	return engine.Query("SELECT * FROM " + table + " WHERE active = 1")
}

func xormExecConcat(engine *xorm.Engine, name string) error {
	// ruleid: vygl.go.database-sql.xorm-sqli
	_, err := engine.Exec("UPDATE users SET last_login = NOW() WHERE name = '" + name + "'")
	return err
}

func xormSQLSafe(engine *xorm.Engine, status string) ([]Order, error) {
	var orders []Order
	// ok: vygl.go.database-sql.xorm-sqli
	err := engine.SQL("SELECT * FROM orders WHERE status = ?", status).Find(&orders)
	return orders, err
}

func xormExecSafe(engine *xorm.Engine, id int64) error {
	// ok: vygl.go.database-sql.xorm-sqli
	_, err := engine.Exec("DELETE FROM users WHERE id = ?", id)
	return err
}

// Only a number rendered by strconv is formatted into the text: nothing injectable.
var fixturePageSize = 20

func xormSQLSprintfNumeric(engine *xorm.Engine, status string) ([]Order, error) {
	var orders []Order
	// ok: vygl.go.database-sql.xorm-sqli
	err := engine.SQL(fmt.Sprintf("SELECT * FROM orders WHERE status = '%s'", strconv.Itoa(fixturePageSize))).Find(&orders)
	return orders, err
}
