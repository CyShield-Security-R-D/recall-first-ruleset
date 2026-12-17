package gormrules

import (
	"fmt"
	"strconv"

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

// Only a number rendered by strconv is formatted into the text: nothing injectable.
var fixturePageSize = 20

func rawSprintfNumeric(db *gorm.DB, id string) *gorm.DB {
	var u User
	// ok: vygl.go.gorm.raw-exec-sprintf
	return db.Raw(fmt.Sprintf("SELECT * FROM users WHERE id = %s", strconv.Itoa(fixturePageSize))).Scan(&u)
}

// The FORMAT is built from a variable; the only argument is a number.
func rawFormatConcat(db *gorm.DB, name string) *gorm.DB {
	var u User
	// ruleid: vygl.go.gorm.raw-exec-sprintf
	return db.Raw(fmt.Sprintf("SELECT * FROM users WHERE name = '"+name+"' LIMIT %d", 10)).Scan(&u)
}

// A format concatenated from constants with a numeric argument stays safe.
const fixtureUserCols = "id, name"

func rawFormatConst(db *gorm.DB, limit int) *gorm.DB {
	var u User
	// ok: vygl.go.gorm.raw-exec-sprintf
	return db.Raw(fmt.Sprintf("SELECT "+fixtureUserCols+" FROM users LIMIT %d", limit)).Scan(&u)
}
