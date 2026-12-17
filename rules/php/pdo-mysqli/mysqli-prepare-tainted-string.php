<?php

function mprepare_concat($conn)
{
    $col = $_GET['sort'];

    // ruleid: vygl.php.pdo-mysqli.mysqli-prepare-tainted-string
    $stmt = mysqli_prepare($conn, "SELECT * FROM users ORDER BY " . $col);
    mysqli_stmt_execute($stmt);
    return $stmt;
}

// Set by the web server, not by the client.
function mprepare_concatServerSetKey($conn)
{
    $col = $_SERVER['DOCUMENT_ROOT'];

    // ok: vygl.php.pdo-mysqli.mysqli-prepare-tainted-string
    $stmt = mysqli_prepare($conn, "SELECT * FROM users ORDER BY " . $col);
    mysqli_stmt_execute($stmt);
    return $stmt;
}

// A request header is client input.
function mprepare_concatClientHeaderKey($conn)
{
    $col = $_SERVER['HTTP_X_ORIGINAL_URL'];

    // ruleid: vygl.php.pdo-mysqli.mysqli-prepare-tainted-string
    $stmt = mysqli_prepare($conn, "SELECT * FROM users ORDER BY " . $col);
    mysqli_stmt_execute($stmt);
    return $stmt;
}

function mprepare_oo_interp($conn)
{
    $table = $_POST['table'];

    // ruleid: vygl.php.pdo-mysqli.mysqli-prepare-tainted-string
    $stmt = $conn->prepare("SELECT * FROM $table WHERE active = 1");
    $stmt->execute();
    return $stmt;
}

function mprepare_safe($conn)
{
    $id = $_GET['id'];

    // ok: vygl.php.pdo-mysqli.mysqli-prepare-tainted-string
    $stmt = $conn->prepare("SELECT * FROM users WHERE id = ?");
    $stmt->bind_param('i', $id);
    $stmt->execute();
    return $stmt;
}

function mprepare_static($conn)
{
    // ok: vygl.php.pdo-mysqli.mysqli-prepare-tainted-string
    return mysqli_prepare($conn, "SELECT * FROM users WHERE id = ?");
}

function pdo_mysqli_mysqli_prepare_tainted_string_sql_argument_binding($db): void
{
    // tainted value passed as a bound parameter next to a constant statement
    // ok: vygl.php.pdo-mysqli.mysqli-prepare-tainted-string
    $db->prepare('SELECT * FROM items WHERE id = ?', [$_GET['id']]);

    // ruleid: vygl.php.pdo-mysqli.mysqli-prepare-tainted-string
    $db->prepare('SELECT * FROM items WHERE id = ' . $_GET['id'], []);
}

function pdo_mysqli_mysqli_prepare_tainted_string_tainted_connection_only($links): void
{
    // only the connection handle is chosen by the request; the statement is constant
    // ok: vygl.php.pdo-mysqli.mysqli-prepare-tainted-string
    mysqli_prepare($links[$_GET['shard']], 'SELECT COUNT(*) FROM items');

    // ruleid: vygl.php.pdo-mysqli.mysqli-prepare-tainted-string
    mysqli_prepare($links[0], 'SELECT COUNT(*) FROM items WHERE owner = ' . $_GET['owner']);
}

function pdo_mysqli_mysqli_prepare_tainted_string_request_accessor_is_not_a_query(): string
{
    // Laravel's request()->query('x') reads a query-string value; it is not $pdo->query()
    // ok: vygl.php.pdo-mysqli.mysqli-prepare-tainted-string
    $type = request()->query('type');

    return strtoupper($type);
}
