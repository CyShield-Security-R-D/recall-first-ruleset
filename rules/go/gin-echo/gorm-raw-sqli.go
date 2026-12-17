package handlers

import (
	"fmt"
	"strconv"

	"github.com/gin-gonic/gin"
	"gorm.io/gorm"
)

var gdb *gorm.DB

type User struct {
	ID   uint
	Name string
}

func ginGormWhere(c *gin.Context) {
	name := c.Query("name")
	var u User
	// ruleid: vygl.go.gin-echo.gorm-raw-sqli
	gdb.Where("name = '" + name + "'").First(&u)
}

func ginGormRaw(c *gin.Context) {
	id := c.Param("id")
	var u User
	// ruleid: vygl.go.gin-echo.gorm-raw-sqli
	gdb.Raw(fmt.Sprintf("SELECT * FROM users WHERE id = %s", id)).Scan(&u)
}

func ginGormOrder(c *gin.Context) {
	col := c.Query("sort")
	var us []User
	// ruleid: vygl.go.gin-echo.gorm-raw-sqli
	gdb.Order(col).Find(&us)
}

func ginGormSafe(c *gin.Context) {
	name := c.Query("name")
	var u User
	// ok: vygl.go.gin-echo.gorm-raw-sqli
	gdb.Where("name = ?", name).First(&u)
}

// Non-request receiver with a same-shaped Query method: not a gin/echo source.
type filterStore struct{}

func (s *filterStore) Query(k string) string { return k }

func applyStoredFilter(s *filterStore) {
	f := s.Query("filter")
	var us []User
	// ok: vygl.go.gin-echo.gorm-raw-sqli
	gdb.Where("name = '" + f + "'").Find(&us)
}

// Sanitizer: numeric parse breaks the taint before the sink.
func ginGormByID(c *gin.Context) {
	id, _ := strconv.Atoi(c.Param("id"))
	var u User
	// ok: vygl.go.gin-echo.gorm-raw-sqli
	gdb.Where(fmt.Sprintf("id = %d", id)).First(&u)
}
