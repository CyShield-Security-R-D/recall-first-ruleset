package store

import (
	"fmt"
	"strconv"

	sq "github.com/Masterminds/squirrel"
)

func squirrelExprSprintf(name string) sq.Sqlizer {
	expr := fmt.Sprintf("name = '%s'", name)
	// ruleid: vygl.go.database-sql.squirrel-sqli
	return sq.Expr(expr)
}

func squirrelWhereSprintf(status string) sq.SelectBuilder {
	// ruleid: vygl.go.database-sql.squirrel-sqli
	return sq.Select("*").From("orders").Where(fmt.Sprintf("status = '%s'", status))
}

func squirrelWhereConcat(table string) sq.SelectBuilder {
	// ruleid: vygl.go.database-sql.squirrel-sqli
	return sq.Select("*").From("orders").Where("table_name = '" + table + "'")
}

func squirrelJoinSprintf(joinTable string) sq.SelectBuilder {
	// ruleid: vygl.go.database-sql.squirrel-sqli
	return sq.Select("u.*").From("users u").Join(fmt.Sprintf("%s ON %s.user_id = u.id", joinTable, joinTable))
}

func squirrelExprSafe(name string) sq.Sqlizer {
	// ok: vygl.go.database-sql.squirrel-sqli
	return sq.Expr("name = ?", name)
}

func squirrelWhereSafe(status string) sq.SelectBuilder {
	// ok: vygl.go.database-sql.squirrel-sqli
	return sq.Select("*").From("orders").Where(sq.Eq{"status": status})
}

// Only a number rendered by strconv is formatted into the text: nothing injectable.
var fixturePageSize = 20

func squirrelExprSprintfNumeric(name string) sq.Sqlizer {
	expr := fmt.Sprintf("name = '%s'", strconv.Itoa(fixturePageSize))
	// ok: vygl.go.database-sql.squirrel-sqli
	return sq.Expr(expr)
}
