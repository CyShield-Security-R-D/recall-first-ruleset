use actix_web::{web, HttpResponse};

async fn import_yaml(body: web::Bytes) -> HttpResponse {
    let raw = body;
    // ruleid: vygl.rust.web.untrusted-deserialization-yaml
    let cfg: Config = serde_yaml::from_slice(&raw).unwrap();
    HttpResponse::Ok().json(cfg)
}

async fn import_bincode(payload: web::Bytes) -> HttpResponse {
    let bytes = payload;
    // ruleid: vygl.rust.web.untrusted-deserialization-yaml
    let cfg: Config = bincode::deserialize(&bytes).unwrap();
    HttpResponse::Ok().json(cfg)
}

async fn import_json(item: web::Json<Config>) -> HttpResponse {
    let cfg = item.into_inner();
    // ok: vygl.rust.web.untrusted-deserialization-yaml
    HttpResponse::Ok().json(cfg)
}
