<?php

function sqlite3_search(SQLite3 $db): void
{
    $name = $_GET['name'];

    // ruleid: vygl.php.pdo-mysqli.sqlite3-sql-injection
    $db->query("SELECT * FROM users WHERE name = '" . $name . "'");
}

// Set by the web server, not by the client.
function sqlite3_searchServerSetKey(SQLite3 $db): void
{
    $name = $_SERVER['DOCUMENT_ROOT'];

    // ok: vygl.php.pdo-mysqli.sqlite3-sql-injection
    $db->query("SELECT * FROM users WHERE name = '" . $name . "'");
}

// A request header is client input.
function sqlite3_searchClientHeaderKey(SQLite3 $db): void
{
    $name = $_SERVER['HTTP_X_ORIGINAL_URL'];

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

function pdo_mysqli_sqlite3_sql_injection_sql_argument_binding($db): void
{
    // tainted value passed as a bound parameter next to a constant statement
    // ok: vygl.php.pdo-mysqli.sqlite3-sql-injection
    $db->query('SELECT * FROM items WHERE id = ?', [$_GET['id']]);

    // ruleid: vygl.php.pdo-mysqli.sqlite3-sql-injection
    $db->query('SELECT * FROM items WHERE id = ' . $_GET['id'], []);
}

function pdo_mysqli_sqlite3_sql_injection_tainted_connection_only($links): void
{
    // only the connection handle is chosen by the request; the statement is constant
    // ok: vygl.php.pdo-mysqli.sqlite3-sql-injection
    sqlite_query($links[$_GET['shard']], 'SELECT COUNT(*) FROM items');

    // ruleid: vygl.php.pdo-mysqli.sqlite3-sql-injection
    sqlite_query($links[0], 'SELECT COUNT(*) FROM items WHERE owner = ' . $_GET['owner']);
}

function pdo_mysqli_sqlite3_sql_injection_request_accessor_is_not_a_query(): string
{
    // Laravel's request()->query('x') reads a query-string value; it is not $pdo->query()
    // ok: vygl.php.pdo-mysqli.sqlite3-sql-injection
    $type = request()->query('type');

    return strtoupper($type);
}
