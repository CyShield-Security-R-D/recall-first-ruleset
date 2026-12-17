package store

import (
	"fmt"
	"strconv"

	"gorm.io/gorm"
)

type User struct {
	ID   uint
	Name string
}

func gormWhereSprintf(db *gorm.DB, name string) *gorm.DB {
	var u User
	// ruleid: vygl.go.database-sql.gorm-where-sprintf
	return db.Where(fmt.Sprintf("name = '%s'", name)).First(&u)
}

func gormOrderSprintf(db *gorm.DB, col string) *gorm.DB {
	var u []User
	// ruleid: vygl.go.database-sql.gorm-where-sprintf
	return db.Order(fmt.Sprintf("%s DESC", col)).Find(&u)
}

func gormHavingSprintf(db *gorm.DB, n string) *gorm.DB {
	var u []User
	// ruleid: vygl.go.database-sql.gorm-where-sprintf
	return db.Group("name").Having(fmt.Sprintf("count(id) > %s", n)).Find(&u)
}

func gormWhereSafe(db *gorm.DB, name string) *gorm.DB {
	var u User
	// ok: vygl.go.database-sql.gorm-where-sprintf
	return db.Where("name = ?", name).First(&u)
}

// Only a number rendered by strconv is formatted into the text: nothing injectable.
var fixturePageSize = 20

func gormWhereSprintfNumeric(db *gorm.DB, name string) *gorm.DB {
	var u User
	// ok: vygl.go.database-sql.gorm-where-sprintf
	return db.Where(fmt.Sprintf("name = '%s'", strconv.Itoa(fixturePageSize))).First(&u)
}

// The FORMAT is built from a variable; the only argument is a number.
func gormWhereFormatConcat(db *gorm.DB, name string) *gorm.DB {
	var u User
	// ruleid: vygl.go.database-sql.gorm-where-sprintf
	return db.Where(fmt.Sprintf("name = '"+name+"' AND id > %d", 10)).First(&u)
}

// A format concatenated from constants with a numeric argument stays safe.
const fixtureIDCol = "id"

func gormWhereFormatConst(db *gorm.DB, min int) *gorm.DB {
	var u User
	// ok: vygl.go.database-sql.gorm-where-sprintf
	return db.Where(fmt.Sprintf(fixtureIDCol+" > %d", min)).First(&u)
}
