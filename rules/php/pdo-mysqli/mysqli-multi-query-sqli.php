<?php

function multi_proc($conn)
{
    $id = $_GET['id'];

    // ruleid: vygl.php.pdo-mysqli.mysqli-multi-query-sqli
    return mysqli_multi_query($conn, "SELECT * FROM users WHERE id = " . $id);
}

// Set by the web server, not by the client.
function multi_procServerSetKey($conn)
{
    $id = $_SERVER['DOCUMENT_ROOT'];

    // ok: vygl.php.pdo-mysqli.mysqli-multi-query-sqli
    return mysqli_multi_query($conn, "SELECT * FROM users WHERE id = " . $id);
}

// A request header is client input.
function multi_procClientHeaderKey($conn)
{
    $id = $_SERVER['HTTP_X_ORIGINAL_URL'];

    // ruleid: vygl.php.pdo-mysqli.mysqli-multi-query-sqli
    return mysqli_multi_query($conn, "SELECT * FROM users WHERE id = " . $id);
}

function multi_oo($conn)
{
    $status = $_POST['status'];

    // ruleid: vygl.php.pdo-mysqli.mysqli-multi-query-sqli
    return $conn->multi_query("UPDATE jobs SET status = '$status'; SELECT ROW_COUNT();");
}

function multi_static($conn)
{
    // ok: vygl.php.pdo-mysqli.mysqli-multi-query-sqli
    return $conn->multi_query("SELECT 1; SELECT 2;");
}

function multi_escaped($conn)
{
    $id = (int) $_GET['id'];

    // ok: vygl.php.pdo-mysqli.mysqli-multi-query-sqli
    return mysqli_multi_query($conn, "SELECT * FROM users WHERE id = " . $id);
}

function pdo_mysqli_mysqli_multi_query_sqli_sql_argument_binding($db): void
{
    // tainted value passed as a bound parameter next to a constant statement
    // ok: vygl.php.pdo-mysqli.mysqli-multi-query-sqli
    $db->multi_query('SELECT * FROM items WHERE id = ?', [$_GET['id']]);

    // ruleid: vygl.php.pdo-mysqli.mysqli-multi-query-sqli
    $db->multi_query('SELECT * FROM items WHERE id = ' . $_GET['id'], []);
}

function pdo_mysqli_mysqli_multi_query_sqli_tainted_connection_only($links): void
{
    // only the connection handle is chosen by the request; the statement is constant
    // ok: vygl.php.pdo-mysqli.mysqli-multi-query-sqli
    mysqli_multi_query($links[$_GET['shard']], 'SELECT COUNT(*) FROM items');

    // ruleid: vygl.php.pdo-mysqli.mysqli-multi-query-sqli
    mysqli_multi_query($links[0], 'SELECT COUNT(*) FROM items WHERE owner = ' . $_GET['owner']);
}

function pdo_mysqli_mysqli_multi_query_sqli_request_accessor_is_not_a_query(): string
{
    // Laravel's request()->query('x') reads a query-string value; it is not $pdo->query()
    // ok: vygl.php.pdo-mysqli.mysqli-multi-query-sqli
    $type = request()->query('type');

    return strtoupper($type);
}
