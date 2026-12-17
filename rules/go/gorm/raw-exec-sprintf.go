package gormrules

import (
	"fmt"

	"gorm.io/gorm"
)

func rawSprintf(db *gorm.DB, id string) *gorm.DB {
	var u User
	// ruleid: vygl.go.gorm.raw-exec-sprintf
	return db.Raw(fmt.Sprintf("SELECT * FROM users WHERE id = %s", id)).Scan(&u)
}

func execSprintf(db *gorm.DB, name string) *gorm.DB {
	// ruleid: vygl.go.gorm.raw-exec-sprintf
	return db.Exec(fmt.Sprintf("DELETE FROM users WHERE name = '%s'", name))
}

func rawSprintfTable(db *gorm.DB, table string) *gorm.DB {
	var u []User
	// ruleid: vygl.go.gorm.raw-exec-sprintf
	return db.Raw(fmt.Sprintf("SELECT * FROM %s", table)).Scan(&u)
}

func rawSafe(db *gorm.DB, id string) *gorm.DB {
	var u User
	// ok: vygl.go.gorm.raw-exec-sprintf
	return db.Raw("SELECT * FROM users WHERE id = ?", id).Scan(&u)
}
