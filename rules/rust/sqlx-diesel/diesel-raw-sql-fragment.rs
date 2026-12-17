use diesel::dsl::sql;
use diesel::prelude::*;
use diesel::sql_types::Bool;

mod users {
    diesel::table! {
        users (id) { id -> diesel::sql_types::Integer, name -> diesel::sql_types::Text, }
    }
}

fn filter_raw(conn: &mut PgConnection, name: String) -> QueryResult<Vec<i32>> {
    use users::users::dsl::*;
    users
        // ruleid: vygl.rust.sqlx-diesel.diesel-raw-sql-fragment
        .filter(sql::<Bool>(&format!("name = '{}'", name)))
        .select(id)
        .load(conn)
}

fn order_raw(conn: &mut PgConnection, col: String) -> QueryResult<Vec<i32>> {
    use users::users::dsl::*;
    users
        // ruleid: vygl.rust.sqlx-diesel.diesel-raw-sql-fragment
        .order(sql::<diesel::sql_types::Text>(format!("{} ASC", col)))
        .select(id)
        .load(conn)
}

fn group_raw(conn: &mut PgConnection, col: String) -> QueryResult<Vec<i32>> {
    use users::users::dsl::*;
    let frag = format!("{}", col);
    users
        // ruleid: vygl.rust.sqlx-diesel.diesel-raw-sql-fragment
        .group_by(sql::<diesel::sql_types::Text>(&frag))
        .select(id)
        .load(conn)
}

fn select_concat(conn: &mut PgConnection, expr: String) -> QueryResult<Vec<i32>> {
    use users::users::dsl::*;
    let frag = String::from("CASE WHEN ") + &expr;
    users
        // ruleid: vygl.rust.sqlx-diesel.diesel-raw-sql-fragment
        .select(sql::<diesel::sql_types::Integer>(&frag))
        .load(conn)
}

fn filter_typed(conn: &mut PgConnection, target: String) -> QueryResult<Vec<i32>> {
    use users::users::dsl::*;
    // ok: vygl.rust.sqlx-diesel.diesel-raw-sql-fragment
    users.filter(name.eq(target)).select(id).load(conn)
}
