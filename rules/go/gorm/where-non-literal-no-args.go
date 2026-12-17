package gormrules

import (
	"gorm.io/gorm"
)

func whereVar(db *gorm.DB, clause string) *gorm.DB {
	var u []User
	// ruleid: vygl.go.gorm.where-non-literal-no-args
	return db.Where(clause).Find(&u)
}

func havingVar(db *gorm.DB, clause string) *gorm.DB {
	var u []User
	// ruleid: vygl.go.gorm.where-non-literal-no-args
	return db.Group("name").Having(clause).Find(&u)
}

func whereConstSafe(db *gorm.DB) *gorm.DB {
	var u []User
	// ok: vygl.go.gorm.where-non-literal-no-args
	return db.Where("active = true").Find(&u)
}

func wherePlaceholderSafe(db *gorm.DB, name string) *gorm.DB {
	var u []User
	// ok: vygl.go.gorm.where-non-literal-no-args
	return db.Where("name = ?", name).Find(&u)
}

func whereStructSafe(db *gorm.DB, name string) *gorm.DB {
	var u []User
	// ok: vygl.go.gorm.where-non-literal-no-args
	return db.Where(User{Name: name}).Find(&u)
}
