use actix_web::{web, HttpResponse};
use actix_files::NamedFile;
use std::fs;
use std::path::{Path, PathBuf};

async fn download(path: web::Path<String>) -> HttpResponse {
    let name = path.into_inner();
    let full = format!("/srv/files/{}", name);
    // ruleid: vygl.rust.web.path-traversal
    let data = fs::read_to_string(&full).unwrap();
    HttpResponse::Ok().body(data)
}

async fn read_query(q: web::Query<FileParams>) -> HttpResponse {
    let p = q.into_inner().file;
    // ruleid: vygl.rust.web.path-traversal
    let data = std::fs::read(p).unwrap();
    HttpResponse::Ok().body(data)
}

// actix-web serving the requested file directly via NamedFile.
async fn serve_named(path: web::Path<String>) -> std::io::Result<NamedFile> {
    let name = path.into_inner();
    // ruleid: vygl.rust.web.path-traversal
    let full = Path::new("/srv/files").join(&name);
    // ruleid: vygl.rust.web.path-traversal
    NamedFile::open(full)
}

// actix-web Form extractor used to build a write path.
async fn upload(form: web::Form<UploadForm>, body: web::Bytes) -> HttpResponse {
    let dest = form.into_inner().filename;
    // ruleid: vygl.rust.web.path-traversal
    fs::write(&dest, &body).unwrap();
    HttpResponse::Ok().finish()
}

// axum Path extractor (destructured) flowing into tokio fs read.
async fn axum_download(Path(name): Path<String>) -> Vec<u8> {
    let full = format!("/var/www/{}", name);
    // ruleid: vygl.rust.web.path-traversal
    tokio::fs::read(&full).await.unwrap()
}

// axum Query extractor flowing into File::open.
async fn axum_query(q: Query<FileParams>) -> HttpResponse {
    let p = q.0.file;
    // ruleid: vygl.rust.web.path-traversal
    let _f = std::fs::File::open(&p).unwrap();
    HttpResponse::Ok().finish()
}

// tower-http ServeFile constructed from request-controlled path.
async fn axum_servefile(Path(name): Path<String>) -> ServeFile {
    // ruleid: vygl.rust.web.path-traversal
    let full = PathBuf::from("/srv/static").join(name);
    // ruleid: vygl.rust.web.path-traversal
    ServeFile::new(full)
}

// axum Json body field used to delete a file.
async fn axum_delete(Json(req): Json<DeleteReq>) -> HttpResponse {
    let p = req.path;
    // ruleid: vygl.rust.web.path-traversal
    fs::remove_file(&p).unwrap();
    HttpResponse::Ok().finish()
}

const BASE: &str = "/srv/files";

async fn safe_download(path: web::Path<String>) -> HttpResponse {
    let name = path.into_inner();
    let base = PathBuf::from(BASE);
    let candidate = base.join(&name).canonicalize().unwrap();
    if !candidate.starts_with(&base) {
        return HttpResponse::Forbidden().finish();
    }
    // ok: vygl.rust.web.path-traversal
    let data = fs::read_to_string(Path::new(BASE)).unwrap();
    HttpResponse::Ok().body(data)
}

// safe: request name passed through sanitize_filename before joining.
async fn safe_sanitized(path: web::Path<String>) -> HttpResponse {
    let name = path.into_inner();
    let clean = sanitize_filename::sanitize(&name);
    let full = Path::new(BASE).join(clean);
    // ok: vygl.rust.web.path-traversal
    let data = fs::read_to_string(full).unwrap();
    HttpResponse::Ok().body(data)
}
