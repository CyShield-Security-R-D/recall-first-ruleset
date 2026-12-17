use sea_orm::{DatabaseBackend, DatabaseConnection, Statement};

async fn raw_lookup(db: &DatabaseConnection, email: String) -> Result<(), sea_orm::DbErr> {
    let sql = format!("SELECT * FROM users WHERE email = '{}'", email);
    // ruleid: vygl.rust.sqlx-diesel.seaorm-raw-sql-injection
    let stmt = Statement::from_string(DatabaseBackend::Postgres, sql);
    db.query_one(stmt).await?;
    Ok(())
}

async fn raw_delete(db: &DatabaseConnection, id: String) -> Result<(), sea_orm::DbErr> {
    // ruleid: vygl.rust.sqlx-diesel.seaorm-raw-sql-injection
    let stmt = Statement::from_string(
        DatabaseBackend::Postgres,
        format!("DELETE FROM users WHERE id = {}", id),
    );
    db.execute(stmt).await?;
    Ok(())
}

async fn raw_values_fmt(db: &DatabaseConnection, col: String) -> Result<(), sea_orm::DbErr> {
    let sql = format!("SELECT * FROM users ORDER BY {}", col);
    // ruleid: vygl.rust.sqlx-diesel.seaorm-raw-sql-injection
    let stmt = Statement::from_sql_and_values(DatabaseBackend::Postgres, sql, []);
    db.query_all(stmt).await?;
    Ok(())
}

async fn raw_concat(db: &DatabaseConnection, name: String) -> Result<(), sea_orm::DbErr> {
    let sql = String::from("SELECT * FROM users WHERE name = ") + &name;
    // ruleid: vygl.rust.sqlx-diesel.seaorm-raw-sql-injection
    let stmt = Statement::from_string(DatabaseBackend::Postgres, sql);
    db.query_one(stmt).await?;
    Ok(())
}

async fn find_by_stmt_fmt(db: &DatabaseConnection, role: String) -> Result<(), sea_orm::DbErr> {
    let sql = format!("SELECT * FROM users WHERE role = '{}'", role);
    // ruleid: vygl.rust.sqlx-diesel.seaorm-raw-sql-injection
    let stmt = Statement::from_string(DatabaseBackend::Postgres, sql);
    // ruleid: vygl.rust.sqlx-diesel.seaorm-raw-sql-injection
    User::find_by_statement(stmt).all(db).await?;
    Ok(())
}

async fn raw_lookup_safe(db: &DatabaseConnection, email: String) -> Result<(), sea_orm::DbErr> {
    // ok: vygl.rust.sqlx-diesel.seaorm-raw-sql-injection
    let stmt = Statement::from_sql_and_values(
        DatabaseBackend::Postgres,
        "SELECT * FROM users WHERE email = $1",
        [email.into()],
    );
    db.query_one(stmt).await?;
    Ok(())
}

async fn static_stmt(db: &DatabaseConnection) -> Result<(), sea_orm::DbErr> {
    // ok: vygl.rust.sqlx-diesel.seaorm-raw-sql-injection
    let stmt = Statement::from_string(DatabaseBackend::Postgres, "SELECT 1");
    db.query_one(stmt).await?;
    Ok(())
}
