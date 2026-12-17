package store

import (
	"gorm.io/gorm"
)

type Account struct {
	ID   uint
	Name string
}

func gormWhereConcat(db *gorm.DB, name string) *gorm.DB {
	var a Account
	// ruleid: vygl.go.database-sql.gorm-where-concat
	return db.Where("name = '" + name + "'").First(&a)
}

func gormOrderConcat(db *gorm.DB, col string) *gorm.DB {
	var a []Account
	// ruleid: vygl.go.database-sql.gorm-where-concat
	return db.Order("created_at " + col).Find(&a)
}

func gormWhereConcatSafe(db *gorm.DB, name string) *gorm.DB {
	var a Account
	// ok: vygl.go.database-sql.gorm-where-concat
	return db.Where("name = ?", name).First(&a)
}

func gormWhereStaticConcat(db *gorm.DB) *gorm.DB {
	var a Account
	// ok: vygl.go.database-sql.gorm-where-concat
	return db.Where("active = " + "true").First(&a)
}
