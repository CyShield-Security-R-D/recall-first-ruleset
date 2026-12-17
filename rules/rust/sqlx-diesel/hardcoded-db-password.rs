use sqlx::postgres::PgConnectOptions;

fn opts_hardcoded() -> PgConnectOptions {
    // ruleid: vygl.rust.sqlx-diesel.hardcoded-db-password
    PgConnectOptions::new()
        .host("db")
        .username("app")
        .password("hunter2-prod-secret")
}

fn builder_hardcoded() -> PgConnectOptions {
    let opts = PgConnectOptions::new();
    // ruleid: vygl.rust.sqlx-diesel.hardcoded-db-password
    opts.password("S3cr3t!")
}

fn opts_from_env() -> PgConnectOptions {
    let pw = std::env::var("DB_PASSWORD").unwrap();
    // ok: vygl.rust.sqlx-diesel.hardcoded-db-password
    PgConnectOptions::new().host("db").username("app").password(&pw)
}
