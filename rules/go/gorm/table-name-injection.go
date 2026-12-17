package gormrules

import (
	"fmt"
	"net/http"
	"strconv"

	"gorm.io/gorm"
)

func tableRequest(w http.ResponseWriter, r *http.Request, db *gorm.DB) {
	tbl := r.URL.Query().Get("table")
	var rows []map[string]interface{}
	// ruleid: vygl.go.gorm.table-name-injection
	db.Table(tbl).Find(&rows)
}

func tableSprintf(db *gorm.DB, tenant string) {
	var rows []map[string]interface{}
	// ruleid: vygl.go.gorm.table-name-injection
	db.Table(fmt.Sprintf("tenant_%s_users", tenant)).Find(&rows)
}

func tableConcat(db *gorm.DB, suffix string) {
	var rows []map[string]interface{}
	// ruleid: vygl.go.gorm.table-name-injection
	db.Table("users_" + suffix).Find(&rows)
}

func tableSafe(w http.ResponseWriter, r *http.Request, db *gorm.DB) {
	key := r.URL.Query().Get("kind")
	tbl := "users"
	if key == "admins" {
		tbl = "admins"
	}
	var rows []map[string]interface{}
	// ok: vygl.go.gorm.table-name-injection
	db.Table(tbl).Find(&rows)
}

// Table resolved through an allowlist map: tainted key never reaches Table.
var tenantTables = map[string]string{"users": "users", "orders": "orders"}

func tableAllowlist(w http.ResponseWriter, r *http.Request, db *gorm.DB) {
	tbl := tenantTables[r.URL.Query().Get("table")]
	var rows []map[string]interface{}
	// ok: vygl.go.gorm.table-name-injection
	db.Table(tbl).Find(&rows)
}

// Numeric shard suffix via strconv.Itoa keeps the identifier structure fixed.
func tableShard(db *gorm.DB, shard int) {
	var rows []map[string]interface{}
	// ok: vygl.go.gorm.table-name-injection
	db.Table("users_" + strconv.Itoa(shard)).Find(&rows)
}

// Only an integer is formatted into the text: nothing injectable.

func tableSprintfNumeric(db *gorm.DB, shard int) {
	var rows []map[string]interface{}
	// ok: vygl.go.gorm.table-name-injection
	db.Table(fmt.Sprintf("tenant_%d_users", shard)).Find(&rows)
}
