package handler

import (
	"database/sql"
	"fmt"
	"net/http"

	"github.com/go-chi/chi/v5"
	"github.com/gorilla/mux"
)

var db *sql.DB

func chiGetUser(w http.ResponseWriter, r *http.Request) {
	id := chi.URLParam(r, "id")
	// ruleid: vygl.go.net-http.chi-mux-sql-injection
	rows, err := db.Query("SELECT * FROM users WHERE id = " + id)
	if err != nil {
		return
	}
	defer rows.Close()
}

func chiDeleteUser(w http.ResponseWriter, r *http.Request) {
	name := chi.URLParam(r, "name")
	// ruleid: vygl.go.net-http.chi-mux-sql-injection
	_, _ = db.Exec(fmt.Sprintf("DELETE FROM users WHERE name = '%s'", name))
}

func chiPrepare(w http.ResponseWriter, r *http.Request) {
	table := chi.URLParam(r, "table")
	// ruleid: vygl.go.net-http.chi-mux-sql-injection
	_, _ = db.Prepare("SELECT * FROM " + table + " WHERE active = true")
}

func muxGetOrder(w http.ResponseWriter, r *http.Request) {
	vars := mux.Vars(r)
	id := vars["id"]
	// ruleid: vygl.go.net-http.chi-mux-sql-injection
	row := db.QueryRow("SELECT * FROM orders WHERE id = " + id)
	_ = row
}

func muxDeleteOrder(w http.ResponseWriter, r *http.Request) {
	vars := mux.Vars(r)
	status := vars["status"]
	// ruleid: vygl.go.net-http.chi-mux-sql-injection
	_, _ = db.Exec(fmt.Sprintf("DELETE FROM orders WHERE status = '%s'", status))
}

func chiGetUserSafe(w http.ResponseWriter, r *http.Request) {
	id := chi.URLParam(r, "id")
	// ok: vygl.go.net-http.chi-mux-sql-injection
	rows, err := db.Query("SELECT * FROM users WHERE id = $1", id)
	if err != nil {
		return
	}
	defer rows.Close()
}

func muxGetOrderSafe(w http.ResponseWriter, r *http.Request) {
	vars := mux.Vars(r)
	id := vars["id"]
	// ok: vygl.go.net-http.chi-mux-sql-injection
	row := db.QueryRow("SELECT * FROM orders WHERE id = $1", id)
	_ = row
}
