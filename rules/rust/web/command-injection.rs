use actix_web::{web, HttpResponse};
use axum::extract::{Json, Path, Query};
use std::process::Command;

// actix: query param used as a command argument.
async fn run_tool(q: web::Query<ToolParams>) -> HttpResponse {
    let params = q.into_inner();
    // ruleid: vygl.rust.web.command-injection
    let out = Command::new("convert").arg(params.filename).output().unwrap();
    HttpResponse::Ok().body(out.stdout)
}

// actix: path segment passed through sh -c.
async fn run_shell(path: web::Path<String>) -> HttpResponse {
    let host = path.into_inner();
    // ruleid: vygl.rust.web.command-injection
    let out = Command::new("sh").arg("-c").arg(format!("ping {}", host)).output().unwrap();
    HttpResponse::Ok().body(out.stdout)
}

// actix: form field spread into args().
async fn run_dynamic(form: web::Form<CmdForm>) -> HttpResponse {
    let f = form.into_inner();
    // ruleid: vygl.rust.web.command-injection
    let out = Command::new("/usr/bin/runner").args(f.extra_args).output().unwrap();
    HttpResponse::Ok().body(out.stdout)
}

// actix: JSON body run through tokio async command.
async fn run_async(body: web::Json<CmdForm>) -> HttpResponse {
    let f = body.into_inner();
    // ruleid: vygl.rust.web.command-injection
    let _ = tokio::process::Command::new("ffmpeg").arg(f.input).spawn();
    HttpResponse::Ok().finish()
}

// axum: query param used as a command argument.
async fn axum_query(Query(params): Query<ToolParams>) -> String {
    // ruleid: vygl.rust.web.command-injection
    let out = Command::new("convert").arg(params.filename).output().unwrap();
    String::from_utf8_lossy(&out.stdout).into_owned()
}

// axum: path segment passed through the subprocess crate's shell exec.
async fn axum_path(Path(host): Path<String>) -> String {
    // ruleid: vygl.rust.web.command-injection
    subprocess::Exec::shell(format!("ping {}", host)).join().unwrap();
    String::new()
}

// axum: JSON body run through duct_sh shell helper.
async fn axum_json(Json(body): Json<CmdForm>) -> String {
    // ruleid: vygl.rust.web.command-injection
    duct_sh::sh(body.input).run().unwrap();
    String::new()
}

// safe: fixed program and no request data reaches the command.
async fn run_fixed() -> HttpResponse {
    // ok: vygl.rust.web.command-injection
    let out = Command::new("uptime").output().unwrap();
    HttpResponse::Ok().body(out.stdout)
}
