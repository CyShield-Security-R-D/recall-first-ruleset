use actix_web::{web, HttpResponse};

async fn login_redirect(q: web::Query<RedirectParams>) -> HttpResponse {
    let next = q.into_inner().next;
    // ruleid: vygl.rust.web.open-redirect
    HttpResponse::Found().insert_header(("Location", next)).finish()
}

async fn axum_redirect(q: web::Query<RedirectParams>) -> axum::response::Redirect {
    let target = q.into_inner().next;
    // ruleid: vygl.rust.web.open-redirect
    axum::response::Redirect::to(&target)
}

fn safe_local_path(raw: String) -> String {
    if raw.starts_with('/') && !raw.starts_with("//") {
        raw
    } else {
        "/".to_string()
    }
}

async fn safe_redirect(q: web::Query<RedirectParams>) -> HttpResponse {
    let dest = safe_local_path(q.into_inner().next);
    // ok: vygl.rust.web.open-redirect
    HttpResponse::Found().insert_header(("Location", dest)).finish()
}
