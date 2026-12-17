package gormrules

import (
	"fmt"
	"strconv"

	"gorm.io/gorm"
)

func orderSprintf(db *gorm.DB, col, dir string) *gorm.DB {
	var u []User
	// ruleid: vygl.go.gorm.order-group-injection
	return db.Order(fmt.Sprintf("%s %s", col, dir)).Find(&u)
}

func orderConcat(db *gorm.DB, col string) *gorm.DB {
	var u []User
	// ruleid: vygl.go.gorm.order-group-injection
	return db.Order(col + " DESC").Find(&u)
}

func groupConcat(db *gorm.DB, col string) *gorm.DB {
	var u []User
	// ruleid: vygl.go.gorm.order-group-injection
	return db.Group("date(created_at), " + col).Find(&u)
}

func distinctSprintf(db *gorm.DB, col string) *gorm.DB {
	var u []User
	// ruleid: vygl.go.gorm.order-group-injection
	return db.Distinct(fmt.Sprintf("%s", col)).Find(&u)
}

func orderAllowlist(db *gorm.DB, key string) *gorm.DB {
	cols := map[string]string{"name": "name ASC", "age": "age DESC"}
	clause := cols[key]
	var u []User
	// ok: vygl.go.gorm.order-group-injection
	return db.Order(clause).Find(&u)
}

// Only a number rendered by strconv is formatted into the text: nothing injectable.
var fixturePageSize = 20

func orderSprintfNumeric(db *gorm.DB, col, dir string) *gorm.DB {
	var u []User
	// ok: vygl.go.gorm.order-group-injection
	return db.Order(fmt.Sprintf("%s %s", strconv.Itoa(fixturePageSize), strconv.Itoa(fixturePageSize))).Find(&u)
}
