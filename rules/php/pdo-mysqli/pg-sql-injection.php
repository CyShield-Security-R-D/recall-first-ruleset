<?php

function pg_search($conn): void
{
    $name = $_GET['name'];

    // ruleid: vygl.php.pdo-mysqli.pg-sql-injection
    pg_query($conn, "SELECT * FROM users WHERE name = '" . $name . "'");
}

// Set by the web server, not by the client.
function pg_searchServerSetKey($conn): void
{
    $name = $_SERVER['DOCUMENT_ROOT'];

    // ok: vygl.php.pdo-mysqli.pg-sql-injection
    pg_query($conn, "SELECT * FROM users WHERE name = '" . $name . "'");
}

// A request header is client input.
function pg_searchClientHeaderKey($conn): void
{
    $name = $_SERVER['HTTP_X_ORIGINAL_URL'];

    // ruleid: vygl.php.pdo-mysqli.pg-sql-injection
    pg_query($conn, "SELECT * FROM users WHERE name = '" . $name . "'");
}

function pg_send_tainted($conn): void
{
    $id = $_POST['id'];

    // ruleid: vygl.php.pdo-mysqli.pg-sql-injection
    pg_send_query($conn, "SELECT * FROM orders WHERE id = " . $id);
}

function pg_exec_tainted($conn): void
{
    $role = $_REQUEST['role'];

    // ruleid: vygl.php.pdo-mysqli.pg-sql-injection
    pg_exec($conn, "DELETE FROM sessions WHERE role = '" . $role . "'");
}

function pg_prepare_tainted($conn): void
{
    $col = $_GET['sort'];

    // ruleid: vygl.php.pdo-mysqli.pg-sql-injection
    pg_prepare($conn, "sort_stmt", "SELECT * FROM items ORDER BY " . $col);
}

function pg_query_params_tainted($conn): void
{
    $table = $_COOKIE['tbl'];

    // ruleid: vygl.php.pdo-mysqli.pg-sql-injection
    pg_query_params($conn, "SELECT * FROM " . $table . " WHERE id = $1", [1]);
}

function pg_safe_params($conn): void
{
    $id = $_GET['id'];

    // ok: vygl.php.pdo-mysqli.pg-sql-injection
    pg_query_params($conn, "SELECT * FROM users WHERE id = $1", [$id]);
}

function pg_safe_int($conn): void
{
    $id = (int) $_GET['id'];

    // ok: vygl.php.pdo-mysqli.pg-sql-injection
    pg_query($conn, "SELECT * FROM users WHERE id = " . $id);
}

function pg_safe_static($conn): void
{
    // ok: vygl.php.pdo-mysqli.pg-sql-injection
    pg_query($conn, "SELECT COUNT(*) FROM users");
}
