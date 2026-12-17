package gormrules

import (
	"fmt"
	"strconv"

	"github.com/gin-gonic/gin"
	"gorm.io/gorm"
)

var gdb *gorm.DB

func ginWhere(c *gin.Context) {
	name := c.Query("name")
	var u []User
	// ruleid: vygl.go.gorm.gin-request-to-query
	gdb.Where("name = '" + name + "'").Find(&u)
	c.JSON(200, u)
}

func ginRaw(c *gin.Context) {
	id := c.Param("id")
	var u User
	// ruleid: vygl.go.gorm.gin-request-to-query
	gdb.Raw(fmt.Sprintf("SELECT * FROM users WHERE id = %s", id)).Scan(&u)
	c.JSON(200, u)
}

func ginOrder(c *gin.Context) {
	sort := c.DefaultQuery("sort", "id")
	var u []User
	// ruleid: vygl.go.gorm.gin-request-to-query
	gdb.Order(sort).Find(&u)
	c.JSON(200, u)
}

func ginSafe(c *gin.Context) {
	name := c.Query("name")
	var u []User
	// ok: vygl.go.gorm.gin-request-to-query
	gdb.Where("name = ?", name).Find(&u)
	c.JSON(200, u)
}

// Same-shaped Query method on a non-gin type: not a request source.
type reportStore struct{}

func (s *reportStore) Query(k string) string { return k }

func storedReport(s *reportStore) {
	name := s.Query("report")
	var u []User
	// ok: vygl.go.gorm.gin-request-to-query
	gdb.Where("name = '" + name + "'").Find(&u)
}

// Numeric parse breaks the taint before the clause.
func ginByID(c *gin.Context) {
	id, _ := strconv.Atoi(c.Param("id"))
	var u User
	// ok: vygl.go.gorm.gin-request-to-query
	gdb.Where("id = " + strconv.Itoa(id)).First(&u)
	c.JSON(200, u)
}

// Allowlist map lookup breaks the taint before the clause.
var sortCols = map[string]string{"name": "name ASC", "age": "age DESC"}

func ginOrderAllowlist(c *gin.Context) {
	clause := sortCols[c.Query("sort")]
	var u []User
	// ok: vygl.go.gorm.gin-request-to-query
	gdb.Order(clause).Find(&u)
	c.JSON(200, u)
}
