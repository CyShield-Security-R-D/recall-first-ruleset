package store

import (
	"fmt"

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
