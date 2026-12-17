use tokio_postgres::Client;

async fn find_orders(client: &Client, customer: String) -> Result<(), tokio_postgres::Error> {
    let sql = format!("SELECT * FROM orders WHERE customer = '{}'", customer);
    // ruleid: vygl.rust.sqlx-diesel.postgres-client-format-injection
    client.query(&sql, &[]).await?;
    Ok(())
}

async fn update_status(client: &Client, id: String) -> Result<(), tokio_postgres::Error> {
    // ruleid: vygl.rust.sqlx-diesel.postgres-client-format-injection
    client
        .execute(&format!("UPDATE orders SET done = true WHERE id = {}", id), &[])
        .await?;
    Ok(())
}

async fn one_row(client: &Client, sku: String) -> Result<(), tokio_postgres::Error> {
    let sql = format!("SELECT price FROM items WHERE sku = '{}'", sku);
    // ruleid: vygl.rust.sqlx-diesel.postgres-client-format-injection
    client.query_one(&sql, &[]).await?;
    Ok(())
}

async fn batch(client: &Client, name: String) -> Result<(), tokio_postgres::Error> {
    let script = format!("INSERT INTO log (msg) VALUES ('{}')", name);
    // ruleid: vygl.rust.sqlx-diesel.postgres-client-format-injection
    client.batch_execute(&script).await?;
    Ok(())
}

async fn simple(client: &Client, name: String) -> Result<(), tokio_postgres::Error> {
    let sql = format!("SELECT * FROM t WHERE name = '{}'", name);
    // ruleid: vygl.rust.sqlx-diesel.postgres-client-format-injection
    client.simple_query(&sql).await?;
    Ok(())
}

async fn prepared(client: &Client, col: String) -> Result<(), tokio_postgres::Error> {
    let sql = format!("SELECT {} FROM t", col);
    // ruleid: vygl.rust.sqlx-diesel.postgres-client-format-injection
    client.prepare(&sql).await?;
    Ok(())
}

async fn raw_q(client: &Client, id: String) -> Result<(), tokio_postgres::Error> {
    let sql = format!("SELECT * FROM t WHERE id = {}", id);
    // ruleid: vygl.rust.sqlx-diesel.postgres-client-format-injection
    client.query_raw(&sql, [] as [String; 0]).await?;
    Ok(())
}

async fn concat_exec(client: &Client, status: String) -> Result<(), tokio_postgres::Error> {
    let sql = String::from("UPDATE t SET done = true WHERE status = ") + &status;
    // ruleid: vygl.rust.sqlx-diesel.postgres-client-format-injection
    client.execute(&sql, &[]).await?;
    Ok(())
}

async fn find_orders_safe(client: &Client, customer: &str) -> Result<(), tokio_postgres::Error> {
    // ok: vygl.rust.sqlx-diesel.postgres-client-format-injection
    client
        .query("SELECT * FROM orders WHERE customer = $1", &[&customer])
        .await?;
    Ok(())
}

async fn static_query(client: &Client) -> Result<(), tokio_postgres::Error> {
    // ok: vygl.rust.sqlx-diesel.postgres-client-format-injection
    client.query("SELECT * FROM orders", &[]).await?;
    Ok(())
}
