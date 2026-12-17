<?php

function sqlite3_search(SQLite3 $db): void
{
    $name = $_GET['name'];

    // ruleid: vygl.php.pdo-mysqli.sqlite3-sql-injection
    $db->query("SELECT * FROM users WHERE name = '" . $name . "'");
}

function sqlite3_single(SQLite3 $db): void
{
    $id = $_POST['id'];

    // ruleid: vygl.php.pdo-mysqli.sqlite3-sql-injection
    $db->querySingle("SELECT name FROM users WHERE id = " . $id);
}

function sqlite3_exec_tainted(SQLite3 $db): void
{
    $role = $_REQUEST['role'];

    // ruleid: vygl.php.pdo-mysqli.sqlite3-sql-injection
    $db->exec("DELETE FROM sessions WHERE role = '" . $role . "'");
}

function sqlite3_prepare_tainted(SQLite3 $db): void
{
    $col = $_GET['sort'];

    // ruleid: vygl.php.pdo-mysqli.sqlite3-sql-injection
    $stmt = $db->prepare("SELECT * FROM items ORDER BY " . $col);
    $stmt->execute();
}

function legacy_sqlite_query($db): void
{
    $name = $_COOKIE['name'];

    // ruleid: vygl.php.pdo-mysqli.sqlite3-sql-injection
    sqlite_query($db, "SELECT * FROM users WHERE name = '" . $name . "'");
}

function sqlite3_safe_prepared(SQLite3 $db): void
{
    $id = $_GET['id'];

    // ok: vygl.php.pdo-mysqli.sqlite3-sql-injection
    $stmt = $db->prepare("SELECT * FROM users WHERE id = :id");
    $stmt->bindValue(':id', $id, SQLITE3_INTEGER);
    $stmt->execute();
}

function sqlite3_safe_int(SQLite3 $db): void
{
    $id = intval($_GET['id']);

    // ok: vygl.php.pdo-mysqli.sqlite3-sql-injection
    $db->query("SELECT * FROM users WHERE id = " . $id);
}

function sqlite3_safe_static(SQLite3 $db): void
{
    // ok: vygl.php.pdo-mysqli.sqlite3-sql-injection
    $db->query("SELECT COUNT(*) FROM users");
}
