package handlers

import (
	"database/sql"
	"fmt"
	"net/http"
	"strconv"
)

var db *sql.DB

func lookupUser(w http.ResponseWriter, r *http.Request) {
	name := r.FormValue("name")
	query := fmt.Sprintf("SELECT * FROM users WHERE name = '%s'", name)
	// ruleid: vygl.go.net-http.sql-injection
	rows, err := db.Query(query)
	if err != nil {
		http.Error(w, "db error", http.StatusInternalServerError)
		return
	}
	defer rows.Close()
}

func searchProducts(w http.ResponseWriter, r *http.Request) {
	term := r.URL.Query().Get("q")
	// ruleid: vygl.go.net-http.sql-injection
	row := db.QueryRow("SELECT id FROM products WHERE title LIKE '%" + term + "%'")
	_ = row
}

func deleteAccount(w http.ResponseWriter, r *http.Request) {
	id := r.PostFormValue("id")
	// ruleid: vygl.go.net-http.sql-injection
	_, _ = db.ExecContext(r.Context(), "DELETE FROM accounts WHERE id = "+id)
}

func lookupUserSafe(w http.ResponseWriter, r *http.Request) {
	name := r.FormValue("name")
	// ok: vygl.go.net-http.sql-injection
	rows, err := db.Query("SELECT * FROM users WHERE name = $1", name)
	if err != nil {
		return
	}
	defer rows.Close()
}

// Same-shaped method on a non-request form type: not an HTTP source.
type reportForm struct{}

func (f *reportForm) FormValue(k string) string { return k }

func runStoredReport(f *reportForm) {
	name := f.FormValue("report")
	// ok: vygl.go.net-http.sql-injection
	rows, _ := db.Query("SELECT * FROM reports WHERE name = '" + name + "'")
	_ = rows
}

// Numeric parse breaks the taint before the query.
func lookupByID(w http.ResponseWriter, r *http.Request) {
	id, _ := strconv.Atoi(r.URL.Query().Get("id"))
	// ok: vygl.go.net-http.sql-injection
	rows, _ := db.Query("SELECT * FROM users WHERE id = " + strconv.Itoa(id))
	_ = rows
}
