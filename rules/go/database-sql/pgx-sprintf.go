package store

import (
	"context"
	"fmt"

	"github.com/jackc/pgx/v5"
	"github.com/jackc/pgx/v5/pgxpool"
)

func pgxQuerySprintf(ctx context.Context, pool *pgxpool.Pool, name string) error {
	q := fmt.Sprintf("SELECT id FROM users WHERE name = '%s'", name)
	// ruleid: vygl.go.database-sql.pgx-sprintf
	_, err := pool.Query(ctx, q)
	return err
}

func pgxExecSprintf(ctx context.Context, pool *pgxpool.Pool, id string) error {
	// ruleid: vygl.go.database-sql.pgx-sprintf
	_, err := pool.Exec(ctx, fmt.Sprintf("DELETE FROM users WHERE id = %s", id))
	return err
}

func pgxConnQueryConcat(ctx context.Context, conn *pgx.Conn, table string) error {
	// ruleid: vygl.go.database-sql.pgx-sprintf
	_, err := conn.Query(ctx, "SELECT * FROM "+table+" WHERE active = true")
	return err
}

func pgxConnExecConcat(ctx context.Context, conn *pgx.Conn, id string) error {
	// ruleid: vygl.go.database-sql.pgx-sprintf
	_, err := conn.Exec(ctx, "DELETE FROM sessions WHERE user_id = "+id)
	return err
}

func pgxQuerySafe(ctx context.Context, pool *pgxpool.Pool, name string) error {
	// ok: vygl.go.database-sql.pgx-sprintf
	_, err := pool.Query(ctx, "SELECT id FROM users WHERE name = $1", name)
	return err
}

func pgxConnExecSafe(ctx context.Context, conn *pgx.Conn, id string) error {
	// ok: vygl.go.database-sql.pgx-sprintf
	_, err := conn.Exec(ctx, "DELETE FROM sessions WHERE user_id = $1", id)
	return err
}
