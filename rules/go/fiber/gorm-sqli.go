package handlers

import (
	"fmt"
	"strconv"

	"github.com/gofiber/fiber/v2"
	"gorm.io/gorm"
)

var gdb *gorm.DB

type User struct {
	ID   uint
	Name string
}

func gormSearch(c *fiber.Ctx) error {
	name := c.Query("name")
	var users []User
	// ruleid: vygl.go.fiber.gorm-sqli
	gdb.Where("name = '" + name + "'").Find(&users)
	return c.JSON(users)
}

func gormRaw(c *fiber.Ctx) error {
	id := c.Params("id")
	var u User
	// ruleid: vygl.go.fiber.gorm-sqli
	gdb.Raw(fmt.Sprintf("SELECT * FROM users WHERE id = %s", id)).Scan(&u)
	return c.JSON(u)
}

func gormOrder(c *fiber.Ctx) error {
	sortBy := c.FormValue("sort")
	var users []User
	// ruleid: vygl.go.fiber.gorm-sqli
	gdb.Order("name " + sortBy).Find(&users)
	return c.JSON(users)
}

func gormSafe(c *fiber.Ctx) error {
	name := c.Query("name")
	var users []User
	// ok: vygl.go.fiber.gorm-sqli
	gdb.Where("name = ?", name).Find(&users)
	return c.JSON(users)
}

func gormByID(c *fiber.Ctx) error {
	id, _ := strconv.Atoi(c.Params("id"))
	var u User
	// ok: vygl.go.fiber.gorm-sqli
	gdb.Raw(fmt.Sprintf("SELECT * FROM users WHERE id = %d", id)).Scan(&u)
	return c.JSON(u)
}

// Same-shaped method call on a non-request value: must NOT be a taint source.
type cfgStore struct{}

func (s *cfgStore) Get(k string) string { return k }

func drainCfg(s *cfgStore) {
	sortBy := s.Get("sort")
	var users []User
	// ok: vygl.go.fiber.gorm-sqli
	gdb.Order("name " + sortBy).Find(&users)
}
