<?php

function legacy_mysql_search(): void
{
    $name = $_GET['name'];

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
