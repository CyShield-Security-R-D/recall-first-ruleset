package gormrules

import (
	"net/http"
	"strconv"

	"gorm.io/gorm"
)

func reqOrder(w http.ResponseWriter, r *http.Request, db *gorm.DB) {
	sortBy := r.URL.Query().Get("sort")
	var u []User
	// ruleid: vygl.go.gorm.request-to-order
	db.Order(sortBy).Find(&u)
}

func reqGroup(w http.ResponseWriter, r *http.Request, db *gorm.DB) {
	groupBy := r.FormValue("group")
	var u []User
	// ruleid: vygl.go.gorm.request-to-order
	db.Group(groupBy).Find(&u)
}

func reqSelect(w http.ResponseWriter, r *http.Request, db *gorm.DB) {
	fields := r.URL.Query().Get("fields")
	var u []User
	// ruleid: vygl.go.gorm.request-to-order
	db.Select(fields).Find(&u)
}

func reqOrderSafe(w http.ResponseWriter, r *http.Request, db *gorm.DB) {
	key := r.URL.Query().Get("sort")
	clause := "id ASC"
	if key == "name" {
		clause = "name ASC"
	}
	var u []User
	// ok: vygl.go.gorm.request-to-order
	db.Order(clause).Find(&u)
}

// Same-shaped FormValue method on a non-request type: not an HTTP source.
type sortForm struct{}

func (f *sortForm) FormValue(k string) string { return k }

func storedOrder(f *sortForm, db *gorm.DB) {
	var u []User
	// ok: vygl.go.gorm.request-to-order
	db.Order(f.FormValue("sort")).Find(&u)
}

// Allowlist map lookup: tainted key never reaches the ORDER BY clause.
var orderCols = map[string]string{"name": "name ASC", "age": "age DESC"}

func reqOrderAllowlist(w http.ResponseWriter, r *http.Request, db *gorm.DB) {
	clause := orderCols[r.URL.Query().Get("sort")]
	var u []User
	// ok: vygl.go.gorm.request-to-order
	db.Order(clause).Find(&u)
}

// Numeric parse breaks the taint before the clause.
func reqOrderByIndex(w http.ResponseWriter, r *http.Request, db *gorm.DB) {
	idx, _ := strconv.Atoi(r.URL.Query().Get("col"))
	var u []User
	// ok: vygl.go.gorm.request-to-order
	db.Order(strconv.Itoa(idx)).Find(&u)
}
