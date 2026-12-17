package gormrules

import (
	"fmt"

	"gorm.io/gorm"
)

type User struct {
	ID   uint
	Name string
	Age  int
}

func whereSprintf(db *gorm.DB, name string) *gorm.DB {
	var u User
	// ruleid: vygl.go.gorm.where-clause-sprintf
	return db.Where(fmt.Sprintf("name = '%s'", name)).First(&u)
}

func orSprintf(db *gorm.DB, role string) *gorm.DB {
	var u []User
	// ruleid: vygl.go.gorm.where-clause-sprintf
	return db.Where("active = true").Or(fmt.Sprintf("role = '%s'", role)).Find(&u)
}

func havingSprintf(db *gorm.DB, n string) *gorm.DB {
	var u []User
	// ruleid: vygl.go.gorm.where-clause-sprintf
	return db.Group("name").Having(fmt.Sprintf("count(id) > %s", n)).Find(&u)
}

func joinsSprintf(db *gorm.DB, org string) *gorm.DB {
	var u []User
	// ruleid: vygl.go.gorm.where-clause-sprintf
	return db.Joins(fmt.Sprintf("JOIN orgs ON orgs.name = '%s'", org)).Find(&u)
}

func whereSafe(db *gorm.DB, name string) *gorm.DB {
	var u User
	// ok: vygl.go.gorm.where-clause-sprintf
	return db.Where("name = ?", name).First(&u)
}
