use actix_web::{web, HttpResponse};

// reqwest async Client builders - every verb is a sink.
async fn fetch_get(q: web::Query<FetchParams>) -> HttpResponse {
    let params = q.into_inner();
    let client = reqwest::Client::new();
    // ruleid: vygl.rust.web.ssrf-reqwest
    let body = client.get(params.url).send().await.unwrap().text().await.unwrap();
    HttpResponse::Ok().body(body)
}

async fn fetch_post(q: web::Json<FetchParams>) -> HttpResponse {
    let target = q.into_inner().url;
    let client = reqwest::Client::new();
    // ruleid: vygl.rust.web.ssrf-reqwest
    let _ = client.post(target).send().await;
    HttpResponse::Ok().finish()
}

async fn fetch_put(q: web::Form<FetchParams>) -> HttpResponse {
    let target = q.into_inner().url;
    let client = reqwest::Client::new();
    // ruleid: vygl.rust.web.ssrf-reqwest
    let _ = client.put(target).send().await;
    HttpResponse::Ok().finish()
}

async fn fetch_delete(q: web::Path<FetchParams>) -> HttpResponse {
    let target = q.into_inner().url;
    let client = reqwest::Client::new();
    // ruleid: vygl.rust.web.ssrf-reqwest
    let _ = client.delete(target).send().await;
    HttpResponse::Ok().finish()
}

async fn fetch_request(q: web::Query<FetchParams>) -> HttpResponse {
    let target = q.into_inner().url;
    let client = reqwest::Client::new();
    // ruleid: vygl.rust.web.ssrf-reqwest
    let _ = client.request(reqwest::Method::GET, target).send().await;
    HttpResponse::Ok().finish()
}

async fn proxy(q: web::Query<FetchParams>) -> HttpResponse {
    let target = q.into_inner().url;
    // ruleid: vygl.rust.web.ssrf-reqwest
    let resp = reqwest::get(target).await.unwrap();
    HttpResponse::Ok().body(resp.text().await.unwrap())
}

// ureq sink from request-derived input.
async fn fetch_ureq(q: web::Query<FetchParams>) -> HttpResponse {
    let target = q.into_inner().url;
    // ruleid: vygl.rust.web.ssrf-reqwest
    let _ = ureq::get(&target).call();
    HttpResponse::Ok().finish()
}

// surf sink.
async fn fetch_surf(q: web::Json<FetchParams>) -> HttpResponse {
    let target = q.into_inner().url;
    // ruleid: vygl.rust.web.ssrf-reqwest
    let _ = surf::get(target).await;
    HttpResponse::Ok().finish()
}

// Url::parse on tainted input feeding a request.
async fn parse_then_fetch(q: web::Query<FetchParams>) -> HttpResponse {
    let target = q.into_inner().url;
    // ruleid: vygl.rust.web.ssrf-reqwest
    let _ = reqwest::Url::parse(&target);
    HttpResponse::Ok().finish()
}

const ALLOWED: &str = "https://api.internal.example.com/health";

async fn fixed_fetch() -> HttpResponse {
    let client = reqwest::Client::new();
    // ok: vygl.rust.web.ssrf-reqwest
    let body = client.get(ALLOWED).send().await.unwrap().text().await.unwrap();
    HttpResponse::Ok().body(body)
}

async fn validated_fetch(q: web::Query<FetchParams>) -> HttpResponse {
    let target = q.into_inner().url;
    let safe = validate_url(&target);
    let client = reqwest::Client::new();
    // ok: vygl.rust.web.ssrf-reqwest
    let _ = client.get(safe).send().await;
    HttpResponse::Ok().finish()
}

fn validate_url(u: &str) -> String {
    u.to_string()
}
