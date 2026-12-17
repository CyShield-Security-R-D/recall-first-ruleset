package gormrules

import (
	"gorm.io/gorm"
)

func whereConcat(db *gorm.DB, name string) *gorm.DB {
	var u User
	// ruleid: vygl.go.gorm.where-clause-concat
	return db.Where("name = '" + name + "'").First(&u)
}

func orConcat(db *gorm.DB, email string) *gorm.DB {
	var u []User
	// ruleid: vygl.go.gorm.where-clause-concat
	return db.Where("active = true").Or("email = '" + email + "'").Find(&u)
}

func notConcat(db *gorm.DB, name string) *gorm.DB {
	var u []User
	// ruleid: vygl.go.gorm.where-clause-concat
	return db.Not("name = '" + name + "'").Find(&u)
}

func joinsConcat(db *gorm.DB, table string) *gorm.DB {
	var u []User
	// ruleid: vygl.go.gorm.where-clause-concat
	return db.Joins("JOIN " + table + " ON " + table + ".user_id = users.id").Find(&u)
}

func whereConcatSafe(db *gorm.DB, name string) *gorm.DB {
	var u User
	// ok: vygl.go.gorm.where-clause-concat
	return db.Where("name = ?", name).First(&u)
}
