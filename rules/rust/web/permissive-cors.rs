use actix_cors::Cors;
use actix_web::{web, App, HttpServer};
use tower_http::cors::{Any, CorsLayer};

fn build_permissive() -> Cors {
    // ruleid: vygl.rust.web.permissive-cors
    Cors::permissive()
}

fn build_wildcard() -> Cors {
    // ruleid: vygl.rust.web.permissive-cors
    Cors::default().allow_any_origin().allow_any_method()
}

fn tower_cors() -> CorsLayer {
    // ruleid: vygl.rust.web.permissive-cors
    CorsLayer::new().allow_origin(Any)
}

fn build_restricted() -> Cors {
    // ok: vygl.rust.web.permissive-cors
    Cors::default()
        .allowed_origin("https://app.example.com")
        .allowed_methods(vec!["GET", "POST"])
}
