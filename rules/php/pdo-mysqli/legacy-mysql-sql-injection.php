<?php

function legacy_mysql_search(): void
{
    $name = $_GET['name'];

    // ruleid: vygl.php.pdo-mysqli.legacy-mysql-sql-injection
    mysql_query("SELECT * FROM users WHERE name = '" . $name . "'");
}

// Set by the web server, not by the client.
function legacy_mysql_searchServerSetKey(): void
{
    $name = $_SERVER['DOCUMENT_ROOT'];

    // ok: vygl.php.pdo-mysqli.legacy-mysql-sql-injection
    mysql_query("SELECT * FROM users WHERE name = '" . $name . "'");
}

// A request header is client input.
function legacy_mysql_searchClientHeaderKey(): void
{
    $name = $_SERVER['HTTP_X_ORIGINAL_URL'];

    // ruleid: vygl.php.pdo-mysqli.legacy-mysql-sql-injection
    mysql_query("SELECT * FROM users WHERE name = '" . $name . "'");
}

function legacy_mysql_unbuffered(): void
{
    $id = $_POST['id'];

    // ruleid: vygl.php.pdo-mysqli.legacy-mysql-sql-injection
    mysql_unbuffered_query("SELECT * FROM orders WHERE id = " . $id);
}

function legacy_mysql_db_query(): void
{
    $role = $_REQUEST['role'];

    // ruleid: vygl.php.pdo-mysqli.legacy-mysql-sql-injection
    mysql_db_query("mydb", "DELETE FROM sessions WHERE role = '" . $role . "'");
}

function legacy_mysql_cookie(): void
{
    $tok = $_COOKIE['token'];

    // ruleid: vygl.php.pdo-mysqli.legacy-mysql-sql-injection
    mysql_query("SELECT * FROM tokens WHERE value = '" . $tok . "'");
}

function legacy_mysql_safe_escaped(): void
{
    $name = mysql_real_escape_string($_GET['name']);

    // ok: vygl.php.pdo-mysqli.legacy-mysql-sql-injection
    mysql_query("SELECT * FROM users WHERE name = '" . $name . "'");
}

function legacy_mysql_safe_int(): void
{
    $id = (int) $_GET['id'];

    // ok: vygl.php.pdo-mysqli.legacy-mysql-sql-injection
    mysql_query("SELECT * FROM users WHERE id = " . $id);
}

function legacy_mysql_safe_static(): void
{
    // ok: vygl.php.pdo-mysqli.legacy-mysql-sql-injection
    mysql_query("SELECT COUNT(*) FROM users");
}

function pdo_mysqli_legacy_mysql_sql_injection_tainted_connection_only($links): void
{
    // only the connection handle is chosen by the request; the statement is constant
    // ok: vygl.php.pdo-mysqli.legacy-mysql-sql-injection
    mysql_db_query($links[$_GET['shard']], 'SELECT COUNT(*) FROM items');

    // ruleid: vygl.php.pdo-mysqli.legacy-mysql-sql-injection
    mysql_db_query($links[0], 'SELECT COUNT(*) FROM items WHERE owner = ' . $_GET['owner']);
}
