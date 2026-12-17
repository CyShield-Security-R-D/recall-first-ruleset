<?php

function sprintf_pdo(PDO $pdo)
{
    $name = $_GET['name'];
    $sql = sprintf("SELECT * FROM users WHERE name = '%s'", $name);

    // ruleid: vygl.php.pdo-mysqli.sprintf-sql-injection
    return $pdo->query($sql);
}

// Set by the web server, not by the client.
function sprintf_pdoServerSetKey(PDO $pdo)
{
    $name = $_SERVER['DOCUMENT_ROOT'];
    $sql = sprintf("SELECT * FROM users WHERE name = '%s'", $name);

    // ok: vygl.php.pdo-mysqli.sprintf-sql-injection
    return $pdo->query($sql);
}

// A request header is client input.
function sprintf_pdoClientHeaderKey(PDO $pdo)
{
    $name = $_SERVER['HTTP_X_ORIGINAL_URL'];
    $sql = sprintf("SELECT * FROM users WHERE name = '%s'", $name);

    // ruleid: vygl.php.pdo-mysqli.sprintf-sql-injection
    return $pdo->query($sql);
}

function sprintf_mysqli($conn)
{
    $email = $_POST['email'];
    $sql = sprintf("SELECT id FROM users WHERE email = '%s'", $email);

    // ruleid: vygl.php.pdo-mysqli.sprintf-sql-injection
    return mysqli_query($conn, $sql);
}

function vsprintf_pdo(PDO $pdo)
{
    $args = [$_REQUEST['role']];
    $sql = vsprintf("DELETE FROM sessions WHERE role = '%s'", $args);

    // ruleid: vygl.php.pdo-mysqli.sprintf-sql-injection
    return $pdo->exec($sql);
}

function sprintf_escaped($conn)
{
    $name = mysqli_real_escape_string($conn, $_GET['name']);
    $sql = sprintf("SELECT * FROM users WHERE name = '%s'", $name);

    // ok: vygl.php.pdo-mysqli.sprintf-sql-injection
    return mysqli_query($conn, $sql);
}

function sprintf_int_cast(PDO $pdo)
{
    $id = (int) $_GET['id'];
    $sql = sprintf("SELECT * FROM users WHERE id = %d", $id);

    // ok: vygl.php.pdo-mysqli.sprintf-sql-injection
    return $pdo->query($sql);
}

function sprintf_intval(PDO $pdo)
{
    $id = intval($_GET['id']);
    $sql = sprintf("SELECT * FROM users WHERE id = %d", $id);

    // ok: vygl.php.pdo-mysqli.sprintf-sql-injection
    return $pdo->query($sql);
}

function sprintf_static(PDO $pdo)
{
    $sql = sprintf("SELECT * FROM users WHERE active = %d", 1);

    // ok: vygl.php.pdo-mysqli.sprintf-sql-injection
    return $pdo->query($sql);
}

function pdo_mysqli_sprintf_sql_injection_sql_argument_binding($db): void
{
    // tainted value passed as a bound parameter next to a constant statement
    // ok: vygl.php.pdo-mysqli.sprintf-sql-injection
    $db->query('SELECT * FROM items WHERE id = ?', [$_GET['id']]);

    // ruleid: vygl.php.pdo-mysqli.sprintf-sql-injection
    $db->query('SELECT * FROM items WHERE id = ' . $_GET['id'], []);
}

function pdo_mysqli_sprintf_sql_injection_tainted_connection_only($links): void
{
    // only the connection handle is chosen by the request; the statement is constant
    // ok: vygl.php.pdo-mysqli.sprintf-sql-injection
    mysqli_query($links[$_GET['shard']], 'SELECT COUNT(*) FROM items');

    // ruleid: vygl.php.pdo-mysqli.sprintf-sql-injection
    mysqli_query($links[0], 'SELECT COUNT(*) FROM items WHERE owner = ' . $_GET['owner']);
}

function pdo_mysqli_sprintf_sql_injection_request_accessor_is_not_a_query(): string
{
    // Laravel's request()->query('x') reads a query-string value; it is not $pdo->query()
    // ok: vygl.php.pdo-mysqli.sprintf-sql-injection
    $type = request()->query('type');

    return strtoupper($type);
}
