package handlers

import (
	"database/sql"
	"fmt"
	"strconv"

	"github.com/gofiber/fiber/v2"
)

var db *sql.DB

func getUser(c *fiber.Ctx) error {
	id := c.Query("id")
	// ruleid: vygl.go.fiber.sql-injection
	rows, err := db.Query("SELECT * FROM users WHERE id = '" + id + "'")
	_ = rows
	return err
}

func getByName(c *fiber.Ctx) error {
	name := c.Params("name")
	q := fmt.Sprintf("SELECT * FROM users WHERE name = '%s'", name)
	// ruleid: vygl.go.fiber.sql-injection
	row := db.QueryRow(q)
	_ = row
	return nil
}

func deleteByForm(c *fiber.Ctx) error {
	uid := c.FormValue("uid")
	// ruleid: vygl.go.fiber.sql-injection
	_, err := db.ExecContext(c.Context(), "DELETE FROM users WHERE id = "+uid)
	return err
}

func getCookie(c *fiber.Ctx) error {
	sess := c.Cookies("session")
	// ruleid: vygl.go.fiber.sql-injection
	row := db.QueryRow("SELECT uid FROM sessions WHERE token = '" + sess + "'")
	_ = row
	return nil
}

func getSafe(c *fiber.Ctx) error {
	id := c.Query("id")
	// ok: vygl.go.fiber.sql-injection
	rows, err := db.Query("SELECT * FROM users WHERE id = $1", id)
	_ = rows
	return err
}

func getByAge(c *fiber.Ctx) error {
	age, _ := strconv.Atoi(c.Query("age"))
	// ok: vygl.go.fiber.sql-injection
	rows, err := db.Query(fmt.Sprintf("SELECT * FROM users WHERE age = %d", age))
	_ = rows
	return err
}

// Same-shaped method call on a non-request value: must NOT be a taint source.
type auditStore struct{}

func (s *auditStore) Get(k string) string { return k }

func drainAudit(s *auditStore) {
	actor := s.Get("actor")
	// ok: vygl.go.fiber.sql-injection
	rows, _ := db.Query("SELECT * FROM audit WHERE actor = '" + actor + "'")
	_ = rows
}
