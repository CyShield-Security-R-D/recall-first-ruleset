<?php

function search_users(mysqli $conn): void
{
    $name = $_GET['name'];

    // ruleid: vygl.php.php-stdlib.sql-injection
    mysqli_query($conn, "SELECT * FROM users WHERE name = '" . $name . "'");
}

function list_orders(PDO $pdo): void
{
    // ruleid: vygl.php.php-stdlib.sql-injection
    $pdo->query("SELECT * FROM orders WHERE status = '" . $_POST['status'] . "'");
}

function delete_row(PDO $pdo): void
{
    // ruleid: vygl.php.php-stdlib.sql-injection
    $pdo->exec("DELETE FROM logs WHERE id = " . $_REQUEST['id']);
}

function pg_search($conn): void
{
    $term = $_GET['q'];

    // ruleid: vygl.php.php-stdlib.sql-injection
    pg_query($conn, "SELECT * FROM posts WHERE title LIKE '%" . $term . "%'");
}

function pg_send($conn): void
{
    $id = $_POST['id'];

    // ruleid: vygl.php.php-stdlib.sql-injection
    pg_send_query($conn, "SELECT * FROM users WHERE id = " . $id);
}

function sqlite3_query($db): void
{
    $name = $_GET['name'];

    // ruleid: vygl.php.php-stdlib.sql-injection
    $db->query("SELECT * FROM items WHERE name = '" . $name . "'");
}

function sqlite3_exec($db): void
{
    $val = $_POST['val'];

    // ruleid: vygl.php.php-stdlib.sql-injection
    $db->exec("UPDATE items SET val = '" . $val . "'");
}

function legacy_mysql_search(): void
{
    $id = $_GET['id'];

    // ruleid: vygl.php.php-stdlib.sql-injection
    mysql_query("SELECT * FROM users WHERE id = " . $id);
}

function sqlsrv_tainted($conn): void
{
    $name = $_REQUEST['name'];

    // ruleid: vygl.php.php-stdlib.sql-injection
    sqlsrv_query($conn, "SELECT * FROM users WHERE name = '" . $name . "'");
}

function oci_tainted($conn): void
{
    $id = $_GET['id'];

    // ruleid: vygl.php.php-stdlib.sql-injection
    $stmt = oci_parse($conn, "SELECT * FROM users WHERE id = " . $id);
}

function odbc_tainted($conn): void
{
    $role = $_COOKIE['role'];

    // ruleid: vygl.php.php-stdlib.sql-injection
    odbc_exec($conn, "SELECT * FROM roles WHERE name = '" . $role . "'");
}

function safe_prepared(PDO $pdo): void
{
    $name = $_GET['name'];

    // ok: vygl.php.php-stdlib.sql-injection
    $stmt = $pdo->prepare("SELECT * FROM users WHERE name = ?");
    $stmt->execute([$name]);
}

function safe_int(mysqli $conn): void
{
    $id = intval($_GET['id']);

    // ok: vygl.php.php-stdlib.sql-injection
    mysqli_query($conn, "SELECT * FROM users WHERE id = " . $id);
}
