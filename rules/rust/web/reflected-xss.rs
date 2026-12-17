use actix_web::{web, HttpResponse};

async fn greet(q: web::Query<GreetParams>) -> HttpResponse {
    let name = q.into_inner().name;
    let page = format!("<h1>Hello {}</h1>", name);
    // ruleid: vygl.rust.web.reflected-xss
    HttpResponse::Ok().content_type("text/html").body(page)
}

async fn search_echo(path: web::Path<String>) -> HttpResponse {
    let term = path.into_inner();
    // ruleid: vygl.rust.web.reflected-xss
    HttpResponse::Ok()
        .content_type("text/html; charset=utf-8")
        .body(format!("<p>Results for {}</p>", term))
}

async fn safe_greet(q: web::Query<GreetParams>) -> HttpResponse {
    let name = htmlescape::encode_minimal(&q.into_inner().name);
    let page = format!("<h1>Hello {}</h1>", name);
    // ok: vygl.rust.web.reflected-xss
    HttpResponse::Ok().content_type("text/html").body(page)
}
