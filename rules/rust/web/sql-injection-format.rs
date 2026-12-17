use actix_web::{web, HttpResponse};
use axum::extract::Path;
use diesel::prelude::*;

async fn search_users(q: web::Query<SearchParams>, pool: web::Data<sqlx::PgPool>) -> HttpResponse {
    let params = q.into_inner();
    // ruleid: vygl.rust.web.sql-injection-format
    let rows = sqlx::query(&format!("SELECT * FROM users WHERE name = '{}'", params.name))
        .fetch_all(pool.get_ref())
        .await
        .unwrap();
    HttpResponse::Ok().json(rows)
}

async fn get_user(path: web::Path<String>, pool: web::Data<sqlx::PgPool>) -> HttpResponse {
    let id = path.into_inner();
    // ruleid: vygl.rust.web.sql-injection-format
    let row = sqlx::query_as::<_, User>(&format!("SELECT * FROM users WHERE id = {}", id))
        .fetch_one(pool.get_ref())
        .await
        .unwrap();
    HttpResponse::Ok().json(row)
}

async fn json_to_diesel(body: web::Json<SearchParams>, conn: &mut diesel::PgConnection) -> HttpResponse {
    let name = body.into_inner().name;
    let sql = format!("SELECT * FROM users WHERE name = '{}'", name);
    // ruleid: vygl.rust.web.sql-injection-format
    let _ = diesel::sql_query(sql).execute(conn);
    HttpResponse::Ok().finish()
}

async fn axum_path_query(path: Path<String>, pool: sqlx::PgPool) -> HttpResponse {
    let id = path.0;
    let sql = format!("SELECT * FROM users WHERE id = {}", id);
    // ruleid: vygl.rust.web.sql-injection-format
    sqlx::query(&sql).fetch_one(&pool).await.unwrap();
    HttpResponse::Ok().finish()
}

async fn safe_search(q: web::Query<SearchParams>, pool: web::Data<sqlx::PgPool>) -> HttpResponse {
    let params = q.into_inner();
    // ok: vygl.rust.web.sql-injection-format
    let rows = sqlx::query("SELECT * FROM users WHERE name = $1")
        .bind(&params.name)
        .fetch_all(pool.get_ref())
        .await
        .unwrap();
    HttpResponse::Ok().json(rows)
}
