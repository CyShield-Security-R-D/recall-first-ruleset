use rusqlite::{params, Connection, Result};

fn add_tag(conn: &Connection, tag: String) -> Result<usize> {
    let sql = format!("INSERT INTO tags (name) VALUES ('{}')", tag);
    // ruleid: vygl.rust.sqlx-diesel.rusqlite-execute-format-injection
    conn.execute(&sql, [])
}

fn delete_user(conn: &Connection, id: String) -> Result<usize> {
    // ruleid: vygl.rust.sqlx-diesel.rusqlite-execute-format-injection
    conn.execute(&format!("DELETE FROM users WHERE id = {}", id), [])
}

fn lookup(conn: &Connection, email: String) -> Result<i64> {
    let sql = format!("SELECT id FROM users WHERE email = '{}'", email);
    // ruleid: vygl.rust.sqlx-diesel.rusqlite-execute-format-injection
    conn.query_row(&sql, [], |r| r.get(0))
}

fn run_batch(conn: &Connection, name: String) -> Result<()> {
    let script = format!("UPDATE settings SET k = '{}'", name);
    // ruleid: vygl.rust.sqlx-diesel.rusqlite-execute-format-injection
    conn.execute_batch(&script)
}

fn prepare_cached_fmt(conn: &Connection, col: String) -> Result<()> {
    let sql = format!("SELECT {} FROM users", col);
    // ruleid: vygl.rust.sqlx-diesel.rusqlite-execute-format-injection
    conn.prepare_cached(&sql)?;
    Ok(())
}

fn query_and_then_fmt(conn: &Connection, name: String) -> Result<i64> {
    let sql = format!("SELECT id FROM users WHERE name = '{}'", name);
    // ruleid: vygl.rust.sqlx-diesel.rusqlite-execute-format-injection
    conn.query_row_and_then(&sql, [], |r| r.get(0))
}

fn concat_execute(conn: &Connection, id: String) -> Result<usize> {
    let sql = String::from("DELETE FROM users WHERE id = ") + &id;
    // ruleid: vygl.rust.sqlx-diesel.rusqlite-execute-format-injection
    conn.execute(&sql, [])
}

fn add_tag_safe(conn: &Connection, tag: String) -> Result<usize> {
    // ok: vygl.rust.sqlx-diesel.rusqlite-execute-format-injection
    conn.execute("INSERT INTO tags (name) VALUES (?1)", params![tag])
}

fn lookup_safe(conn: &Connection, email: String) -> Result<i64> {
    // ok: vygl.rust.sqlx-diesel.rusqlite-execute-format-injection
    conn.query_row("SELECT id FROM users WHERE email = ?1", params![email], |r| r.get(0))
}
