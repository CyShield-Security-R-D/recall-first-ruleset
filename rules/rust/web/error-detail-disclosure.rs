use actix_web::HttpResponse;

async fn create_widget(pool: &sqlx::PgPool) -> HttpResponse {
    match sqlx::query("INSERT INTO widgets DEFAULT VALUES").execute(pool).await {
        Ok(_) => HttpResponse::Ok().finish(),
        Err(e) => {
            let detail = format!("{:?}", e);
            // ruleid: vygl.rust.web.error-detail-disclosure
            HttpResponse::InternalServerError().body(detail)
        }
    }
}

async fn parse_thing(input: &str) -> HttpResponse {
    match input.parse::<i64>() {
        Ok(_) => HttpResponse::Ok().finish(),
        Err(e) => {
            // ruleid: vygl.rust.web.error-detail-disclosure
            HttpResponse::BadRequest().body(e.to_string())
        }
    }
}

async fn safe_create(pool: &sqlx::PgPool) -> HttpResponse {
    match sqlx::query("INSERT INTO widgets DEFAULT VALUES").execute(pool).await {
        Ok(_) => HttpResponse::Ok().finish(),
        Err(e) => {
            tracing::error!("widget insert failed: {:?}", e);
            // ok: vygl.rust.web.error-detail-disclosure
            HttpResponse::InternalServerError().body("internal error")
        }
    }
}

// safe: `.to_string()` on a non-error value is not error disclosure (the old
// unanchored `$E.to_string()` used to flag this).
async fn show_count(count: usize) -> HttpResponse {
    // ok: vygl.rust.web.error-detail-disclosure
    HttpResponse::Ok().body(count.to_string())
}
