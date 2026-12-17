package handlers

import (
	"database/sql"
	"fmt"
	"strconv"

	"github.com/gin-gonic/gin"
	"github.com/labstack/echo/v4"
)

var db *sql.DB

func ginLookupUser(c *gin.Context) {
	name := c.Query("name")
	query := fmt.Sprintf("SELECT * FROM users WHERE name = '%s'", name)
	// ruleid: vygl.go.gin-echo.gin-sql-injection
	rows, err := db.Query(query)
	if err != nil {
		return
	}
	defer rows.Close()
}

func ginDeleteByParam(c *gin.Context) {
	id := c.Param("id")
	// ruleid: vygl.go.gin-echo.gin-sql-injection
	_, _ = db.ExecContext(c.Request.Context(), "DELETE FROM accounts WHERE id = "+id)
}

func echoSearch(c echo.Context) error {
	term := c.QueryParam("q")
	// ruleid: vygl.go.gin-echo.gin-sql-injection
	row := db.QueryRow("SELECT id FROM products WHERE title LIKE '%" + term + "%'")
	_ = row
	return nil
}

func ginLookupUserSafe(c *gin.Context) {
	name := c.Query("name")
	// ok: vygl.go.gin-echo.gin-sql-injection
	rows, err := db.Query("SELECT * FROM users WHERE name = $1", name)
	if err != nil {
		return
	}
	defer rows.Close()
}

// Non-request receiver with a same-shaped Query method: not a gin/echo source.
type reportStore struct{}

func (s *reportStore) Query(k string) string { return k }

func runStoredReport(s *reportStore) {
	name := s.Query("report")
	// ok: vygl.go.gin-echo.gin-sql-injection
	rows, _ := db.Query("SELECT * FROM reports WHERE name = '" + name + "'")
	_ = rows
}

// Sanitizer: numeric parse breaks the taint before the sink.
func ginLookupByID(c *gin.Context) {
	id, _ := strconv.Atoi(c.Query("id"))
	// ok: vygl.go.gin-echo.gin-sql-injection
	rows, _ := db.Query("SELECT * FROM users WHERE id = " + strconv.Itoa(id))
	_ = rows
}
