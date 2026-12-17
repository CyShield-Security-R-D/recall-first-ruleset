package gormrules

import (
	"gorm.io/gorm"
)

func rawConcat(db *gorm.DB, id string) *gorm.DB {
	var u User
	// ruleid: vygl.go.gorm.raw-exec-concat
	return db.Raw("SELECT * FROM users WHERE id = " + id).Scan(&u)
}

func execConcat(db *gorm.DB, name string) *gorm.DB {
	// ruleid: vygl.go.gorm.raw-exec-concat
	return db.Exec("DELETE FROM users WHERE name = '" + name + "'")
}

func rawConcatSafe(db *gorm.DB, id string) *gorm.DB {
	var u User
	// ok: vygl.go.gorm.raw-exec-concat
	return db.Raw("SELECT * FROM users WHERE id = ?", id).Scan(&u)
}

func rawLiteralSafe(db *gorm.DB) *gorm.DB {
	var u []User
	// ok: vygl.go.gorm.raw-exec-concat
	return db.Raw("SELECT * FROM " + "users").Scan(&u)
}
