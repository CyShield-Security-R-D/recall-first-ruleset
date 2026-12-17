use tracing::info;

fn log_url() {
    let url = std::env::var("DATABASE_URL").unwrap();
    // ruleid: vygl.rust.sqlx-diesel.db-credentials-logged
    info!("connecting to database at {}", url);
}

fn print_url() {
    let url = std::env::var("DATABASE_URL").unwrap();
    // ruleid: vygl.rust.sqlx-diesel.db-credentials-logged
    println!("DATABASE_URL = {}", url);
}

struct Cfg {
    database_url: String,
}

fn log_cfg(cfg: &Cfg) {
    // ruleid: vygl.rust.sqlx-diesel.db-credentials-logged
    tracing::debug!("config: {}", cfg.database_url);
}

fn log_host(cfg: &Cfg) {
    let host = "db.internal";
    // ok: vygl.rust.sqlx-diesel.db-credentials-logged
    info!("connecting to host {}", host);
}

fn use_url() -> String {
    // ok: vygl.rust.sqlx-diesel.db-credentials-logged
    std::env::var("DATABASE_URL").unwrap()
}

struct User {
    password: String,
}

// A `.password` on a non-config object is not a DB-credential source (the old
// unanchored `$DB.password` used to flag this).
fn log_user(user: &User) {
    // ok: vygl.rust.sqlx-diesel.db-credentials-logged
    tracing::debug!("user secret len: {}", user.password);
}
