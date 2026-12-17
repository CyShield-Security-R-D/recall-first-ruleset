package store

import (
	"fmt"
	"strconv"

	"github.com/beego/beego/v2/client/orm"
)

type User struct {
	ID   int
	Name string
}

func beegoRawSprintf(o orm.Ormer, name string) ([]User, error) {
	var users []User
	q := fmt.Sprintf("SELECT * FROM users WHERE name = '%s'", name)
	// ruleid: vygl.go.database-sql.beego-orm-sqli
	_, err := o.Raw(q).QueryRows(&users)
	return users, err
}

func beegoRawConcat(o orm.Ormer, table string) ([]User, error) {
	var users []User
	// ruleid: vygl.go.database-sql.beego-orm-sqli
	_, err := o.Raw("SELECT * FROM " + table + " WHERE active = 1").QueryRows(&users)
	return users, err
}

func beegoExecSprintf(o orm.Ormer, id string) error {
	// ruleid: vygl.go.database-sql.beego-orm-sqli
	_, err := o.Raw(fmt.Sprintf("DELETE FROM users WHERE id = %s", id)).Exec()
	return err
}

func beegoRawSafe(o orm.Ormer, name string) ([]User, error) {
	var users []User
	// ok: vygl.go.database-sql.beego-orm-sqli
	_, err := o.Raw("SELECT * FROM users WHERE name = ?", name).QueryRows(&users)
	return users, err
}

func beegoExecSafe(o orm.Ormer, id int) error {
	// ok: vygl.go.database-sql.beego-orm-sqli
	_, err := o.Raw("DELETE FROM users WHERE id = ?", id).Exec()
	return err
}

// Only a number rendered by strconv is formatted into the text: nothing injectable.
var fixturePageSize = 20

func beegoRawSprintfNumeric(o orm.Ormer, name string) ([]User, error) {
	var users []User
	q := fmt.Sprintf("SELECT * FROM users WHERE name = '%s'", strconv.Itoa(fixturePageSize))
	// ok: vygl.go.database-sql.beego-orm-sqli
	_, err := o.Raw(q).QueryRows(&users)
	return users, err
}
