use sea_query::{Expr, Query};

fn order_cust(col: String) -> String {
    let frag = format!("{} DESC", col);
    // ruleid: vygl.rust.sqlx-diesel.seaquery-cust-expr-injection
    let expr = Expr::cust(&frag);
    let _ = expr;
    String::new()
}

fn filter_cust_values(name: String) -> String {
    let tmpl = format!("name = '{}'", name);
    // ruleid: vygl.rust.sqlx-diesel.seaquery-cust-expr-injection
    let expr = Expr::cust_with_values(&tmpl, [1]);
    let _ = expr;
    String::new()
}

fn concat_cust(role: String) -> String {
    let frag = String::from("role = ") + &role;
    // ruleid: vygl.rust.sqlx-diesel.seaquery-cust-expr-injection
    let expr = sea_query::Expr::cust(&frag);
    let _ = expr;
    String::new()
}

fn safe_cust_with_values(id: i32) -> String {
    // ok: vygl.rust.sqlx-diesel.seaquery-cust-expr-injection
    let expr = Expr::cust_with_values("id = $1", [id]);
    let _ = expr;
    let _ = Query::select();
    String::new()
}

fn safe_static_cust() -> String {
    // ok: vygl.rust.sqlx-diesel.seaquery-cust-expr-injection
    let expr = Expr::cust("created_at > now() - interval '1 day'");
    let _ = expr;
    String::new()
}
