use sqlx::PgPool;

async fn list_unchecked(pool: &PgPool, limit: i64) -> anyhow::Result<()> {
    // ruleid: vygl.rust.sqlx-diesel.sqlx-unchecked-macro
    sqlx::query_unchecked!("SELECT * FROM users LIMIT ?", limit)
        .fetch_all(pool)
        .await?;
    Ok(())
}

async fn typed_unchecked(pool: &PgPool) -> anyhow::Result<()> {
    // ruleid: vygl.rust.sqlx-diesel.sqlx-unchecked-macro
    sqlx::query_as_unchecked!(User, "SELECT id, name FROM users")
        .fetch_all(pool)
        .await?;
    Ok(())
}

async fn scalar_unchecked(pool: &PgPool) -> anyhow::Result<()> {
    // ruleid: vygl.rust.sqlx-diesel.sqlx-unchecked-macro
    query_scalar_unchecked!("SELECT count(*) FROM users")
        .fetch_one(pool)
        .await?;
    Ok(())
}

async fn file_unchecked(pool: &PgPool) -> anyhow::Result<()> {
    // ruleid: vygl.rust.sqlx-diesel.sqlx-unchecked-macro
    sqlx::query_file_unchecked!("queries/list.sql")
        .fetch_all(pool)
        .await?;
    Ok(())
}

async fn file_as_unchecked(pool: &PgPool) -> anyhow::Result<()> {
    // ruleid: vygl.rust.sqlx-diesel.sqlx-unchecked-macro
    query_file_as_unchecked!(User, "queries/users.sql")
        .fetch_all(pool)
        .await?;
    Ok(())
}

async fn file_scalar_unchecked(pool: &PgPool) -> anyhow::Result<()> {
    // ruleid: vygl.rust.sqlx-diesel.sqlx-unchecked-macro
    sqlx::query_file_scalar_unchecked!("queries/count.sql")
        .fetch_one(pool)
        .await?;
    Ok(())
}

async fn list_checked(pool: &PgPool, limit: i64) -> anyhow::Result<()> {
    // ok: vygl.rust.sqlx-diesel.sqlx-unchecked-macro
    sqlx::query!("SELECT id FROM users LIMIT $1", limit)
        .fetch_all(pool)
        .await?;
    Ok(())
}

struct User {
    id: i64,
    name: String,
}
