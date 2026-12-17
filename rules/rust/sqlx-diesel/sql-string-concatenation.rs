fn build_filter(role: &str) -> String {
    let base = String::from("SELECT * FROM users WHERE role = ");
    // ruleid: vygl.rust.sqlx-diesel.sql-string-concatenation
    base + &role.to_string()
}

fn build_order(col: &str) -> String {
    let base = String::from("SELECT * FROM users ORDER BY ");
    // ruleid: vygl.rust.sqlx-diesel.sql-string-concatenation
    base + col.as_str()
}

fn append_clause(name: &str) -> String {
    let mut q = String::from("UPDATE settings SET k = ");
    // ruleid: vygl.rust.sqlx-diesel.sql-string-concatenation
    q.push_str(&name.to_string());
    q
}

fn append_format(name: &str) -> String {
    let mut q = String::from("SELECT * FROM users WHERE name = ");
    // ruleid: vygl.rust.sqlx-diesel.sql-string-concatenation
    q.push_str(&format!("'{}'", name));
    q
}

fn plus_eq(role: &str) -> String {
    let mut q = String::from("SELECT * FROM users WHERE role = ");
    // ruleid: vygl.rust.sqlx-diesel.sql-string-concatenation
    q += &role.to_string();
    q
}

fn plus_format(col: &str) -> String {
    let base = String::from("SELECT * FROM t ORDER BY ");
    // ruleid: vygl.rust.sqlx-diesel.sql-string-concatenation
    base + &format!("{}", col)
}

fn join_non_sql(prefix: String, suffix: &str) -> String {
    // ok: vygl.rust.sqlx-diesel.sql-string-concatenation
    prefix + suffix
}

fn static_query() -> &'static str {
    // ok: vygl.rust.sqlx-diesel.sql-string-concatenation
    "SELECT * FROM users WHERE id = $1"
}
