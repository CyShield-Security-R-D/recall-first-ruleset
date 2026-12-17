<?php

function pdo_get(PDO $pdo)
{
    $id = $_GET['id'];

    // ruleid: vygl.php.pdo-mysqli.pdo-query-sqli
    return $pdo->query("SELECT * FROM users WHERE id = " . $id);
}

// Set by the web server, not by the client.
function pdo_getServerSetKey(PDO $pdo)
{
    $id = $_SERVER['DOCUMENT_ROOT'];

    // ok: vygl.php.pdo-mysqli.pdo-query-sqli
    return $pdo->query("SELECT * FROM users WHERE id = " . $id);
}

// A request header is client input.
function pdo_getClientHeaderKey(PDO $pdo)
{
    $id = $_SERVER['HTTP_X_ORIGINAL_URL'];

    // ruleid: vygl.php.pdo-mysqli.pdo-query-sqli
    return $pdo->query("SELECT * FROM users WHERE id = " . $id);
}

function pdo_interp(PDO $pdo)
{
    $name = $_POST['name'];

    // ruleid: vygl.php.pdo-mysqli.pdo-query-sqli
    return $pdo->query("SELECT * FROM users WHERE name = '$name'");
}

function pdo_exec(PDO $pdo)
{
    $role = $_REQUEST['role'];

    // ruleid: vygl.php.pdo-mysqli.pdo-query-sqli
    $pdo->exec("DELETE FROM sessions WHERE role = '" . $role . "'");
}

function pdo_cookie(PDO $pdo)
{
    $sid = $_COOKIE['sid'];

    // ruleid: vygl.php.pdo-mysqli.pdo-query-sqli
    return $pdo->query("SELECT * FROM sessions WHERE id = '$sid'", PDO::FETCH_ASSOC);
}

function pdo_prepared(PDO $pdo)
{
    $id = $_GET['id'];

    // ok: vygl.php.pdo-mysqli.pdo-query-sqli
    $stmt = $pdo->prepare("SELECT * FROM users WHERE id = ?");
    $stmt->execute([$id]);
    return $stmt;
}

function pdo_int_cast(PDO $pdo)
{
    $id = (int) $_GET['id'];

    // ok: vygl.php.pdo-mysqli.pdo-query-sqli
    return $pdo->query("SELECT * FROM users WHERE id = " . $id);
}

function pdo_static(PDO $pdo)
{
    // ok: vygl.php.pdo-mysqli.pdo-query-sqli
    return $pdo->query("SELECT * FROM users WHERE active = 1");
}

function pdo_mysqli_pdo_query_sqli_sql_argument_binding($db): void
{
    // tainted value passed as a bound parameter next to a constant statement
    // ok: vygl.php.pdo-mysqli.pdo-query-sqli
    $db->query('SELECT * FROM items WHERE id = ?', [$_GET['id']]);

    // ruleid: vygl.php.pdo-mysqli.pdo-query-sqli
    $db->query('SELECT * FROM items WHERE id = ' . $_GET['id'], []);
}

function pdo_mysqli_pdo_query_sqli_request_accessor_is_not_a_query(): string
{
    // Laravel's request()->query('x') reads a query-string value; it is not $pdo->query()
    // ok: vygl.php.pdo-mysqli.pdo-query-sqli
    $type = request()->query('type');

    return strtoupper($type);
}
