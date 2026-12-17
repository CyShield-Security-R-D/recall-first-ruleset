package gormrules

import (
	"net/http"
	"strconv"

	"gorm.io/gorm"
)

func reqWhere(w http.ResponseWriter, r *http.Request, db *gorm.DB) {
	clause := r.URL.Query().Get("filter")
	var u []User
	// ruleid: vygl.go.gorm.request-to-where
	db.Where(clause).Find(&u)
}

func reqHaving(w http.ResponseWriter, r *http.Request, db *gorm.DB) {
	having := r.FormValue("having")
	var u []User
	// ruleid: vygl.go.gorm.request-to-where
	db.Group("name").Having(having).Find(&u)
}

func reqJoins(w http.ResponseWriter, r *http.Request, db *gorm.DB) {
	join := r.URL.Query().Get("join")
	var u []User
	// ruleid: vygl.go.gorm.request-to-where
	db.Joins(join).Find(&u)
}

func reqWhereSafe(w http.ResponseWriter, r *http.Request, db *gorm.DB) {
	name := r.URL.Query().Get("name")
	var u []User
	// ok: vygl.go.gorm.request-to-where
	db.Where("name = ?", name).Find(&u)
}

// Same-shaped FormValue method on a non-request type: not an HTTP source.
type filterForm struct{}

func (f *filterForm) FormValue(k string) string { return k }

func storedWhere(f *filterForm, db *gorm.DB) {
	var u []User
	// ok: vygl.go.gorm.request-to-where
	db.Where(f.FormValue("filter")).Find(&u)
}

// Numeric parse breaks the taint before the clause.
func reqWhereByID(w http.ResponseWriter, r *http.Request, db *gorm.DB) {
	id, _ := strconv.Atoi(r.URL.Query().Get("id"))
	var u []User
	// ok: vygl.go.gorm.request-to-where
	db.Where("id = " + strconv.Itoa(id)).Find(&u)
}
