use sqlx::postgres::{PgConnectOptions, PgSslMode};

fn opts_no_tls() -> PgConnectOptions {
    // ruleid: vygl.rust.sqlx-diesel.db-tls-disabled
    PgConnectOptions::new().host("db").ssl_mode(PgSslMode::Disable)
}

fn url_no_tls() -> &'static str {
    // ruleid: vygl.rust.sqlx-diesel.db-tls-disabled
    "postgres://app@db:5432/app?sslmode=disable"
}

fn mysql_no_tls() -> &'static str {
    // ruleid: vygl.rust.sqlx-diesel.db-tls-disabled
    "mysql://app@db:3306/app?ssl-mode=DISABLED"
}

fn opts_tls() -> PgConnectOptions {
    // ok: vygl.rust.sqlx-diesel.db-tls-disabled
    PgConnectOptions::new().host("db").ssl_mode(PgSslMode::VerifyFull)
}

fn url_tls() -> &'static str {
    // ok: vygl.rust.sqlx-diesel.db-tls-disabled
    "postgres://app@db:5432/app?sslmode=verify-full"
}
