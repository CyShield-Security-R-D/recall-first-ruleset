package gormrules

import (
	"fmt"
	"net/http"
	"strconv"

	"gorm.io/gorm"
)

func pluckRequest(w http.ResponseWriter, r *http.Request, db *gorm.DB) {
	col := r.URL.Query().Get("column")
	var names []string
	// ruleid: vygl.go.gorm.pluck-tainted-column
	db.Model(&User{}).Pluck(col, &names)
}

func pluckSprintf(db *gorm.DB, prefix string) {
	var vals []string
	// ruleid: vygl.go.gorm.pluck-tainted-column
	db.Model(&User{}).Pluck(fmt.Sprintf("%s_name", prefix), &vals)
}

func pluckConcat(db *gorm.DB, col string) {
	var vals []string
	// ruleid: vygl.go.gorm.pluck-tainted-column
	db.Model(&User{}).Pluck("max(" + col + ")", &vals)
}

func pluckSafe(db *gorm.DB) {
	var names []string
	// ok: vygl.go.gorm.pluck-tainted-column
	db.Model(&User{}).Pluck("name", &names)
}

// Column resolved through an allowlist map: tainted key never reaches Pluck.
var pluckCols = map[string]string{"name": "name", "email": "email"}

func pluckAllowlist(w http.ResponseWriter, r *http.Request, db *gorm.DB) {
	col := pluckCols[r.URL.Query().Get("column")]
	var vals []string
	// ok: vygl.go.gorm.pluck-tainted-column
	db.Model(&User{}).Pluck(col, &vals)
}

// Numeric suffix via strconv.Itoa keeps the identifier structure fixed.
func pluckIndexed(db *gorm.DB, n int) {
	var vals []string
	// ok: vygl.go.gorm.pluck-tainted-column
	db.Model(&User{}).Pluck("col_"+strconv.Itoa(n), &vals)
}

func pluckSprintfIndexed(db *gorm.DB, n int) {
	var vals []string
	// ok: vygl.go.gorm.pluck-tainted-column
	db.Model(&User{}).Pluck(fmt.Sprintf("col_%s", strconv.Itoa(n)), &vals)
}

// Only an integer is formatted into the text: nothing injectable.

func pluckSprintfNumeric(db *gorm.DB, shard int) {
	var vals []string
	// ok: vygl.go.gorm.pluck-tainted-column
	db.Model(&User{}).Pluck(fmt.Sprintf("%d_name", shard), &vals)
}
