<?php

function mysqli_proc($conn)
{
    $id = $_GET['id'];

    // ruleid: vygl.php.pdo-mysqli.mysqli-query-sqli
    return mysqli_query($conn, "SELECT * FROM users WHERE id = " . $id);
}

// Set by the web server, not by the client.
function mysqli_procServerSetKey($conn)
{
    $id = $_SERVER['DOCUMENT_ROOT'];

    // ok: vygl.php.pdo-mysqli.mysqli-query-sqli
    return mysqli_query($conn, "SELECT * FROM users WHERE id = " . $id);
}

// A request header is client input.
function mysqli_procClientHeaderKey($conn)
{
    $id = $_SERVER['HTTP_X_ORIGINAL_URL'];

    // ruleid: vygl.php.pdo-mysqli.mysqli-query-sqli
    return mysqli_query($conn, "SELECT * FROM users WHERE id = " . $id);
}

function mysqli_oo($conn)
{
    $name = $_POST['name'];

    // ruleid: vygl.php.pdo-mysqli.mysqli-query-sqli
    return $conn->query("SELECT * FROM users WHERE name = '$name'");
}

function mysqli_realquery($conn)
{
    $email = $_REQUEST['email'];

    // ruleid: vygl.php.pdo-mysqli.mysqli-query-sqli
    mysqli_real_query($conn, "UPDATE users SET seen = 1 WHERE email = '" . $email . "'");
}

function mysqli_oo_realquery($conn)
{
    $tok = $_COOKIE['tok'];

    // ruleid: vygl.php.pdo-mysqli.mysqli-query-sqli
    $conn->real_query("DELETE FROM tokens WHERE value = '$tok'");
}

function mysqli_send_query_tainted($conn)
{
    $role = $_SERVER['HTTP_X_ROLE'];

    // ruleid: vygl.php.pdo-mysqli.mysqli-query-sqli
    mysqli_send_query($conn, "SELECT * FROM roles WHERE name = '$role'");
}

function mysqli_execute_query_tainted($conn)
{
    $table = $_GET['tbl'];

    // ruleid: vygl.php.pdo-mysqli.mysqli-query-sqli
    $conn->execute_query("SELECT * FROM " . $table);
}

function mysqli_from_files($conn)
{
    $name = $_FILES['upload']['name'];

    // ruleid: vygl.php.pdo-mysqli.mysqli-query-sqli
    return mysqli_query($conn, "INSERT INTO uploads (name) VALUES ('" . $name . "')");
}

function mysqli_prepared($conn)
{
    $id = $_GET['id'];

    // ok: vygl.php.pdo-mysqli.mysqli-query-sqli
    $stmt = $conn->prepare("SELECT * FROM users WHERE id = ?");
    $stmt->bind_param('i', $id);
    $stmt->execute();
    return $stmt;
}

function mysqli_escaped($conn)
{
    $name = mysqli_real_escape_string($conn, $_POST['name']);

    // ok: vygl.php.pdo-mysqli.mysqli-query-sqli
    return mysqli_query($conn, "SELECT * FROM users WHERE name = '" . $name . "'");
}

function mysqli_static($conn)
{
    // ok: vygl.php.pdo-mysqli.mysqli-query-sqli
    return mysqli_query($conn, "SELECT COUNT(*) FROM users");
}

function pdo_mysqli_mysqli_query_sqli_sql_argument_binding($db): void
{
    // tainted value passed as a bound parameter next to a constant statement
    // ok: vygl.php.pdo-mysqli.mysqli-query-sqli
    $db->query('SELECT * FROM items WHERE id = ?', [$_GET['id']]);

    // ruleid: vygl.php.pdo-mysqli.mysqli-query-sqli
    $db->query('SELECT * FROM items WHERE id = ' . $_GET['id'], []);
}

function pdo_mysqli_mysqli_query_sqli_tainted_connection_only($links): void
{
    // only the connection handle is chosen by the request; the statement is constant
    // ok: vygl.php.pdo-mysqli.mysqli-query-sqli
    mysqli_query($links[$_GET['shard']], 'SELECT COUNT(*) FROM items');

    // ruleid: vygl.php.pdo-mysqli.mysqli-query-sqli
    mysqli_query($links[0], 'SELECT COUNT(*) FROM items WHERE owner = ' . $_GET['owner']);
}

function pdo_mysqli_mysqli_query_sqli_request_accessor_is_not_a_query(): string
{
    // Laravel's request()->query('x') reads a query-string value; it is not $pdo->query()
    // ok: vygl.php.pdo-mysqli.mysqli-query-sqli
    $type = request()->query('type');

    return strtoupper($type);
}
