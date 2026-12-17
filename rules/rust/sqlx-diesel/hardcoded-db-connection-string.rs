use sqlx::postgres::PgPoolOptions;

async fn connect_hardcoded() -> Result<sqlx::PgPool, sqlx::Error> {
    // ruleid: vygl.rust.sqlx-diesel.hardcoded-db-connection-string
    let url = "postgres://admin:s3cr3tP@ss@db.internal:5432/app";
    PgPoolOptions::new().connect(url).await
}

async fn connect_mysql() -> Result<sqlx::MySqlPool, sqlx::Error> {
    // ruleid: vygl.rust.sqlx-diesel.hardcoded-db-connection-string
    let url = "mysql://root:rootpw@127.0.0.1:3306/shop";
    sqlx::MySqlPool::connect(url).await
}

async fn connect_env() -> Result<sqlx::PgPool, sqlx::Error> {
    // ok: vygl.rust.sqlx-diesel.hardcoded-db-connection-string
    let url = std::env::var("DATABASE_URL").expect("DATABASE_URL not set");
    PgPoolOptions::new().connect(&url).await
}

fn no_password_url() -> &'static str {
    // ok: vygl.rust.sqlx-diesel.hardcoded-db-connection-string
    "postgres://localhost:5432/app"
}
