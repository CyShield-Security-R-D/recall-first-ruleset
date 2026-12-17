use sqlx::PgPool;

async fn fetch_user(pool: &PgPool, id: String) -> anyhow::Result<()> {
    let sql = format!("SELECT * FROM users WHERE id = {}", id);
    // ruleid: vygl.rust.sqlx-diesel.sqlx-query-format-injection
    sqlx::query(&sql).fetch_one(pool).await?;
    Ok(())
}

async fn fetch_inline(pool: &PgPool, name: String) -> anyhow::Result<()> {
    // ruleid: vygl.rust.sqlx-diesel.sqlx-query-format-injection
    sqlx::query(&format!("SELECT * FROM users WHERE name = '{}'", name))
        .fetch_one(pool)
        .await?;
    Ok(())
}

async fn fetch_query_as(pool: &PgPool, role: String) -> anyhow::Result<()> {
    let sql = format!("SELECT * FROM users WHERE role = '{}'", role);
    // ruleid: vygl.rust.sqlx-diesel.sqlx-query-format-injection
    sqlx::query_as::<_, (i64,)>(&sql).fetch_all(pool).await?;
    Ok(())
}

async fn count_scalar(pool: &PgPool, tenant: String) -> anyhow::Result<()> {
    // ruleid: vygl.rust.sqlx-diesel.sqlx-query-format-injection
    sqlx::query_scalar(&format!("SELECT count(*) FROM t WHERE tenant = {}", tenant))
        .fetch_one(pool)
        .await?;
    Ok(())
}

async fn query_with_sink(pool: &PgPool, dept: String) -> anyhow::Result<()> {
    let sql = format!("SELECT * FROM emp WHERE dept = '{}'", dept);
    // ruleid: vygl.rust.sqlx-diesel.sqlx-query-format-injection
    sqlx::query_with(&sql, Default::default()).fetch_all(pool).await?;
    Ok(())
}

async fn query_as_with_sink(pool: &PgPool, role: String) -> anyhow::Result<()> {
    let sql = format!("SELECT * FROM users WHERE role = '{}'", role);
    // ruleid: vygl.rust.sqlx-diesel.sqlx-query-format-injection
    sqlx::query_as_with::<_, (i64,), _>(&sql, Default::default()).fetch_all(pool).await?;
    Ok(())
}

async fn scalar_with_sink(pool: &PgPool, t: String) -> anyhow::Result<()> {
    let sql = format!("SELECT count(*) FROM t WHERE x = '{}'", t);
    // ruleid: vygl.rust.sqlx-diesel.sqlx-query-format-injection
    sqlx::query_scalar_with(&sql, Default::default()).fetch_one(pool).await?;
    Ok(())
}

async fn raw_sql_sink(pool: &PgPool, name: String) -> anyhow::Result<()> {
    let sql = format!("DROP TABLE {}", name);
    // ruleid: vygl.rust.sqlx-diesel.sqlx-query-format-injection
    sqlx::raw_sql(&sql).execute(pool).await?;
    Ok(())
}

async fn concat_sink(pool: &PgPool, role: String) -> anyhow::Result<()> {
    let sql = String::from("SELECT * FROM users WHERE role = ") + &role;
    // ruleid: vygl.rust.sqlx-diesel.sqlx-query-format-injection
    sqlx::query(&sql).fetch_all(pool).await?;
    Ok(())
}

async fn unqualified_import(pool: &PgPool, id: String) -> anyhow::Result<()> {
    use sqlx::query;
    let sql = format!("SELECT * FROM t WHERE id = {}", id);
    // ruleid: vygl.rust.sqlx-diesel.sqlx-query-format-injection
    query(&sql).fetch_one(pool).await?;
    Ok(())
}

async fn fetch_user_safe(pool: &PgPool, id: i64) -> anyhow::Result<()> {
    // ok: vygl.rust.sqlx-diesel.sqlx-query-format-injection
    sqlx::query("SELECT * FROM users WHERE id = $1")
        .bind(id)
        .fetch_one(pool)
        .await?;
    Ok(())
}

async fn fetch_static(pool: &PgPool) -> anyhow::Result<()> {
    // ok: vygl.rust.sqlx-diesel.sqlx-query-format-injection
    sqlx::query("SELECT * FROM users").fetch_all(pool).await?;
    Ok(())
}
