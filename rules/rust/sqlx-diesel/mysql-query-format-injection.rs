use mysql::prelude::*;
use mysql::*;

fn find_by_name(conn: &mut PooledConn, name: String) -> Result<Vec<Row>> {
    let sql = format!("SELECT * FROM users WHERE name = '{}'", name);
    // ruleid: vygl.rust.sqlx-diesel.mysql-query-format-injection
    conn.query(&sql)
}

fn first_by_id(conn: &mut PooledConn, id: String) -> Result<Option<Row>> {
    // ruleid: vygl.rust.sqlx-diesel.mysql-query-format-injection
    conn.query_first(&format!("SELECT * FROM users WHERE id = {}", id))
}

fn delete_by_email(conn: &mut PooledConn, email: String) -> Result<()> {
    let sql = format!("DELETE FROM users WHERE email = '{}'", email);
    // ruleid: vygl.rust.sqlx-diesel.mysql-query-format-injection
    conn.query_drop(&sql)
}

fn iter_by_name(conn: &mut PooledConn, name: String) -> Result<Vec<Row>> {
    let sql = format!("SELECT * FROM users WHERE name = '{}'", name);
    // ruleid: vygl.rust.sqlx-diesel.mysql-query-format-injection
    conn.query_iter(&sql)?;
    Ok(vec![])
}

fn exec_fmt(conn: &mut PooledConn, id: String) -> Result<()> {
    let sql = format!("DELETE FROM users WHERE id = {}", id);
    // ruleid: vygl.rust.sqlx-diesel.mysql-query-format-injection
    conn.exec_drop(&sql, ())
}

fn batch_fmt(conn: &mut PooledConn, t: String) -> Result<()> {
    let sql = format!("INSERT INTO logs (msg) VALUES ('{}')", t);
    // ruleid: vygl.rust.sqlx-diesel.mysql-query-format-injection
    conn.exec_batch(&sql, std::iter::empty::<()>())
}

fn concat_query(conn: &mut PooledConn, role: String) -> Result<Vec<Row>> {
    let sql = String::from("SELECT * FROM users WHERE role = ") + &role;
    // ruleid: vygl.rust.sqlx-diesel.mysql-query-format-injection
    conn.query(&sql)
}

fn find_by_name_safe(conn: &mut PooledConn, name: String) -> Result<Vec<Row>> {
    // ok: vygl.rust.sqlx-diesel.mysql-query-format-injection
    conn.exec("SELECT * FROM users WHERE name = :name", params! { "name" => name })
}

fn list_all(conn: &mut PooledConn) -> Result<Vec<Row>> {
    // ok: vygl.rust.sqlx-diesel.mysql-query-format-injection
    conn.query("SELECT * FROM users")
}
