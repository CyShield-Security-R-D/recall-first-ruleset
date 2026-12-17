use sqlx::{Postgres, QueryBuilder};

fn build_filter(role: String) -> QueryBuilder<'static, Postgres> {
    let mut qb: QueryBuilder<Postgres> = QueryBuilder::new("SELECT * FROM users WHERE role = ");
    let frag = format!("'{}'", role);
    // ruleid: vygl.rust.sqlx-diesel.sqlx-querybuilder-push-injection
    qb.push(&frag);
    qb
}

fn build_order(col: String) -> QueryBuilder<'static, Postgres> {
    let mut qb: QueryBuilder<Postgres> = QueryBuilder::new("SELECT * FROM t ORDER BY ");
    // ruleid: vygl.rust.sqlx-diesel.sqlx-querybuilder-push-injection
    qb.push(format!("{} ASC", col));
    qb
}

fn build_concat(name: String) -> QueryBuilder<'static, Postgres> {
    let mut qb: QueryBuilder<Postgres> = QueryBuilder::new("SELECT * FROM t WHERE name = ");
    let frag = String::from("'") + &name;
    // ruleid: vygl.rust.sqlx-diesel.sqlx-querybuilder-push-injection
    qb.push_unseparated(&frag);
    qb
}

fn build_safe(role: String) -> QueryBuilder<'static, Postgres> {
    let mut qb: QueryBuilder<Postgres> = QueryBuilder::new("SELECT * FROM users WHERE role = ");
    // ok: vygl.rust.sqlx-diesel.sqlx-querybuilder-push-injection
    qb.push_bind(role);
    qb
}

fn build_static() -> QueryBuilder<'static, Postgres> {
    let mut qb: QueryBuilder<Postgres> = QueryBuilder::new("SELECT * FROM users");
    // ok: vygl.rust.sqlx-diesel.sqlx-querybuilder-push-injection
    qb.push(" ORDER BY id");
    qb
}
