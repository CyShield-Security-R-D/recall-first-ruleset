use diesel::prelude::*;
use diesel::sql_types::Text;

fn search_users(conn: &mut PgConnection, term: String) -> QueryResult<usize> {
    let raw = format!("SELECT * FROM users WHERE name LIKE '%{}%'", term);
    // ruleid: vygl.rust.sqlx-diesel.diesel-sql-query-injection
    diesel::sql_query(raw).execute(conn)
}

fn delete_by_status(conn: &mut PgConnection, status: String) -> QueryResult<usize> {
    // ruleid: vygl.rust.sqlx-diesel.diesel-sql-query-injection
    diesel::sql_query(format!("DELETE FROM jobs WHERE status = '{}'", status)).execute(conn)
}

fn order_dynamic(conn: &mut PgConnection, col: String) -> QueryResult<usize> {
    let frag = format!("name = '{}'", col);
    // ruleid: vygl.rust.sqlx-diesel.diesel-sql-query-injection
    diesel::dsl::sql::<diesel::sql_types::Bool>(&frag);
    Ok(0)
}

fn sql_query_concat(conn: &mut PgConnection, role: String) -> QueryResult<usize> {
    let raw = String::from("SELECT * FROM users WHERE role = ") + &role;
    // ruleid: vygl.rust.sqlx-diesel.diesel-sql-query-injection
    sql_query(raw).execute(conn)
}

fn search_users_safe(conn: &mut PgConnection, term: String) -> QueryResult<usize> {
    // ok: vygl.rust.sqlx-diesel.diesel-sql-query-injection
    diesel::sql_query("SELECT * FROM users WHERE name LIKE $1")
        .bind::<Text, _>(term)
        .execute(conn)
}

fn count_all(conn: &mut PgConnection) -> QueryResult<usize> {
    // ok: vygl.rust.sqlx-diesel.diesel-sql-query-injection
    diesel::sql_query("SELECT count(*) FROM users").execute(conn)
}
