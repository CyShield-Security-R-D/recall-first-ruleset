package gormrules

import (
	"fmt"

	"gorm.io/gorm"
)

func selectSprintf(db *gorm.DB, extra string) *gorm.DB {
	var u []User
	// ruleid: vygl.go.gorm.select-injection
	return db.Select(fmt.Sprintf("id, name, %s", extra)).Find(&u)
}

func selectConcat(db *gorm.DB, cols string) *gorm.DB {
	var u []User
	// ruleid: vygl.go.gorm.select-injection
	return db.Select("id, " + cols).Find(&u)
}

func selectSafe(db *gorm.DB) *gorm.DB {
	var u []User
	// ok: vygl.go.gorm.select-injection
	return db.Select("id, name, age").Find(&u)
}

func selectPlaceholderSafe(db *gorm.DB, amount int) *gorm.DB {
	var u []User
	// ok: vygl.go.gorm.select-injection
	return db.Select("id, name, ? as bonus", amount).Find(&u)
}
