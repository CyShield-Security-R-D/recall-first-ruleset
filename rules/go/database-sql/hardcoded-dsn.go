package store

import (
	"database/sql"
	"os"
)

func openHardcodedPostgres() (*sql.DB, error) {
	// ruleid: vygl.go.database-sql.hardcoded-dsn
	return sql.Open("postgres", "postgres://admin:s3cr3t@db.internal:5432/app?sslmode=disable")
}

func openHardcodedMysql() (*sql.DB, error) {
	// ruleid: vygl.go.database-sql.hardcoded-dsn
	return sql.Open("mysql", "root:password=hunter2@tcp(127.0.0.1:3306)/app")
}

func openFromEnv() (*sql.DB, error) {
	// ok: vygl.go.database-sql.hardcoded-dsn
	return sql.Open("postgres", os.Getenv("DATABASE_URL"))
}

func openNoCreds() (*sql.DB, error) {
	// ok: vygl.go.database-sql.hardcoded-dsn
	return sql.Open("postgres", "postgres://localhost:5432/app?sslmode=require")
}
