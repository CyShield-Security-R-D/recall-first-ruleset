<?php

function search_users(mysqli $conn): void
{
    $name = $_GET['name'];

    // ruleid: vygl.php.php-stdlib.sql-injection
    mysqli_query($conn, "SELECT * FROM users WHERE name = '" . $name . "'");
}

// Set by the web server, not by the client.
function search_usersServerSetKey(mysqli $conn): void
{
    $name = $_SERVER['DOCUMENT_ROOT'];

    // ok: vygl.php.php-stdlib.sql-injection
    mysqli_query($conn, "SELECT * FROM users WHERE name = '" . $name . "'");
}

// A request header is client input.
function search_usersClientHeaderKey(mysqli $conn): void
{
    $name = $_SERVER['HTTP_X_ORIGINAL_URL'];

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

function php_stdlib_sql_injection_sql_argument_binding($db): void
{
    // tainted value passed as a bound parameter next to a constant statement
    // ok: vygl.php.php-stdlib.sql-injection
    $db->query('SELECT * FROM items WHERE id = ?', [$_GET['id']]);

    // ruleid: vygl.php.php-stdlib.sql-injection
    $db->query('SELECT * FROM items WHERE id = ' . $_GET['id'], []);
}

function php_stdlib_sql_injection_tainted_connection_only($links): void
{
    // only the connection handle is chosen by the request; the statement is constant
    // ok: vygl.php.php-stdlib.sql-injection
    mysqli_query($links[$_GET['shard']], 'SELECT COUNT(*) FROM items');

    // ruleid: vygl.php.php-stdlib.sql-injection
    mysqli_query($links[0], 'SELECT COUNT(*) FROM items WHERE owner = ' . $_GET['owner']);
}

function php_stdlib_sql_injection_request_accessor_is_not_a_query(): string
{
    // Laravel's request()->query('x') reads a query-string value; it is not $pdo->query()
    // ok: vygl.php.php-stdlib.sql-injection
    $type = request()->query('type');

    return strtoupper($type);
}

function php_stdlib_sql_injection_sql_argument_position($conn): void
{
    // pg_prepare takes the statement name first: the SQL text is the LAST argument
    // ruleid: vygl.php.php-stdlib.sql-injection
    pg_prepare($conn, 'find_item', 'SELECT * FROM items WHERE id = ' . $_GET['id']);

    // ruleid: vygl.php.php-stdlib.sql-injection
    pg_prepare('find_item', 'SELECT * FROM items WHERE id = ' . $_GET['id']);

    // only the statement name comes from the request; the SQL text is constant
    // ok: vygl.php.php-stdlib.sql-injection
    pg_prepare($conn, 'stmt_' . $_GET['slot'], 'SELECT * FROM items WHERE id = $1');

    // the connection argument of pg_query_params is optional
    // ruleid: vygl.php.php-stdlib.sql-injection
    pg_query_params("SELECT * FROM items WHERE name = '" . $_GET['name'] . "' AND owner = $1", [1]);

    // ok: vygl.php.php-stdlib.sql-injection
    pg_query_params('SELECT * FROM items WHERE name = $1', [$_GET['name']]);

    // ok: vygl.php.php-stdlib.sql-injection
    pg_query_params($conn, 'SELECT * FROM items WHERE name = $1', [$_GET['name']]);

    // the link identifier of ibase_query / fbird_query is optional
    // ruleid: vygl.php.php-stdlib.sql-injection
    ibase_query('SELECT * FROM items WHERE id = ' . $_GET['id']);

    // ruleid: vygl.php.php-stdlib.sql-injection
    fbird_query('SELECT * FROM items WHERE id = ' . $_GET['id']);
}
