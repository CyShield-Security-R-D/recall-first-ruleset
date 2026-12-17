package gormrules

import (
	"fmt"
	"strconv"

	"gorm.io/gorm"
	"gorm.io/gorm/clause"
)

func updateExprSprintf(db *gorm.DB, col string) *gorm.DB {
	// ruleid: vygl.go.gorm.expr-injection
	return db.Model(&User{}).Update("age", gorm.Expr(fmt.Sprintf("%s + 1", col)))
}

func whereExprConcat(db *gorm.DB, frag string) *gorm.DB {
	var u []User
	// ruleid: vygl.go.gorm.expr-injection
	return db.Where(gorm.Expr("id IN (" + frag + ")")).Find(&u)
}

func clauseExprSprintf(amount string) clause.Expr {
	// ruleid: vygl.go.gorm.expr-injection
	return clause.Expr{SQL: fmt.Sprintf("price * %s", amount)}
}

func updateExprSafe(db *gorm.DB, factor int) *gorm.DB {
	// ok: vygl.go.gorm.expr-injection
	return db.Model(&User{}).Update("age", gorm.Expr("age * ?", factor))
}

// Only a number rendered by strconv is formatted into the text: nothing injectable.
var fixturePageSize = 20

func updateExprSprintfNumeric(db *gorm.DB, col string) *gorm.DB {
	// ok: vygl.go.gorm.expr-injection
	return db.Model(&User{}).Update("age", gorm.Expr(fmt.Sprintf("%s + 1", strconv.Itoa(fixturePageSize))))
}
