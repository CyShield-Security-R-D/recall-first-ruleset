package gormrules

import (
	"fmt"
	"net/http"
	"strconv"

	"gorm.io/gorm"
)

func reqRaw(w http.ResponseWriter, r *http.Request, db *gorm.DB) {
	id := r.URL.Query().Get("id")
	var u User
	// ruleid: vygl.go.gorm.request-to-raw-exec
	db.Raw("SELECT * FROM users WHERE id = " + id).Scan(&u)
}

func reqExec(w http.ResponseWriter, r *http.Request, db *gorm.DB) {
	name := r.FormValue("name")
	// ruleid: vygl.go.gorm.request-to-raw-exec
	db.Exec(fmt.Sprintf("DELETE FROM users WHERE name = '%s'", name))
}

func reqRawSafe(w http.ResponseWriter, r *http.Request, db *gorm.DB) {
	id := r.URL.Query().Get("id")
	var u User
	// ok: vygl.go.gorm.request-to-raw-exec
	db.Raw("SELECT * FROM users WHERE id = ?", id).Scan(&u)
}

// Same-shaped FormValue method on a non-request type: not an HTTP source.
type queryForm struct{}

func (f *queryForm) FormValue(k string) string { return k }

func storedExec(f *queryForm, db *gorm.DB) {
	// ok: vygl.go.gorm.request-to-raw-exec
	db.Exec("DELETE FROM audit WHERE tag = '" + f.FormValue("tag") + "'")
}

// Numeric parse breaks the taint before the raw SQL.
func reqRawByID(w http.ResponseWriter, r *http.Request, db *gorm.DB) {
	id, _ := strconv.Atoi(r.URL.Query().Get("id"))
	var u User
	// ok: vygl.go.gorm.request-to-raw-exec
	db.Raw("SELECT * FROM users WHERE id = " + strconv.Itoa(id)).Scan(&u)
}
