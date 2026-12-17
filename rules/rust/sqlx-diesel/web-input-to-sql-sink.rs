use actix_web::web;
use axum::extract::{Path, Query};
use diesel::prelude::*;
use sqlx::PgPool;
use std::collections::HashMap;

async fn get_user(path: Path<String>, pool: PgPool) -> String {
    let id = path.0;
    let sql = format!("SELECT name FROM users WHERE id = {}", id);
    // ruleid: vygl.rust.sqlx-diesel.web-input-to-sql-sink
    sqlx::query(&sql).fetch_one(&pool).await.unwrap();
    "ok".into()
}

async fn search(query: Query<HashMap<String, String>>, pool: PgPool) -> String {
    let term = query.0.get("q").cloned().unwrap_or_default();
    let sql = format!("SELECT * FROM items WHERE name LIKE '%{}%'", term);
    // ruleid: vygl.rust.sqlx-diesel.web-input-to-sql-sink
    sqlx::query(&sql).fetch_all(&pool).await.unwrap();
    "ok".into()
}

async fn json_to_diesel(payload: axum::extract::Json<String>, conn: &mut diesel::PgConnection) -> String {
    let name = payload.0;
    let sql = format!("SELECT * FROM users WHERE name = '{}'", name);
    // ruleid: vygl.rust.sqlx-diesel.web-input-to-sql-sink
    let _ = diesel::sql_query(sql).execute(conn);
    "ok".into()
}

async fn actix_path_to_query(path: web::Path<String>, pool: PgPool) -> String {
    let id = path.into_inner();
    let sql = format!("SELECT * FROM users WHERE id = {}", id);
    // ruleid: vygl.rust.sqlx-diesel.web-input-to-sql-sink
    sqlx::query(&sql).fetch_one(&pool).await.unwrap();
    "ok".into()
}

async fn get_user_safe(Path(id): Path<i64>, pool: PgPool) -> String {
    // ok: vygl.rust.sqlx-diesel.web-input-to-sql-sink
    sqlx::query("SELECT name FROM users WHERE id = $1")
        .bind(id)
        .fetch_one(&pool)
        .await
        .unwrap();
    "ok".into()
}

async fn internal_query(pool: PgPool) -> String {
    let id = 42;
    let sql = format!("SELECT name FROM users WHERE id = {}", id);
    // ok: vygl.rust.sqlx-diesel.web-input-to-sql-sink
    sqlx::query(&sql).fetch_one(&pool).await.unwrap();
    "ok".into()
}
