<?php

function prepare_concat(PDO $pdo)
{
    $col = $_GET['sort'];

    // ruleid: vygl.php.pdo-mysqli.pdo-prepare-tainted-string
    $stmt = $pdo->prepare("SELECT * FROM users ORDER BY " . $col);
    $stmt->execute();
    return $stmt;
}

// Set by the web server, not by the client.
function prepare_concatServerSetKey(PDO $pdo)
{
    $col = $_SERVER['DOCUMENT_ROOT'];

    // ok: vygl.php.pdo-mysqli.pdo-prepare-tainted-string
    $stmt = $pdo->prepare("SELECT * FROM users ORDER BY " . $col);
    $stmt->execute();
    return $stmt;
}

// A request header is client input.
function prepare_concatClientHeaderKey(PDO $pdo)
{
    $col = $_SERVER['HTTP_X_ORIGINAL_URL'];

    // ruleid: vygl.php.pdo-mysqli.pdo-prepare-tainted-string
    $stmt = $pdo->prepare("SELECT * FROM users ORDER BY " . $col);
    $stmt->execute();
    return $stmt;
}

function prepare_interp(PDO $pdo)
{
    $table = $_POST['table'];

    // ruleid: vygl.php.pdo-mysqli.pdo-prepare-tainted-string
    $stmt = $pdo->prepare("SELECT * FROM $table WHERE active = 1");
    $stmt->execute();
    return $stmt;
}

function prepare_safe(PDO $pdo)
{
    $id = $_GET['id'];

    // ok: vygl.php.pdo-mysqli.pdo-prepare-tainted-string
    $stmt = $pdo->prepare("SELECT * FROM users WHERE id = :id");
    $stmt->bindValue(':id', $id);
    $stmt->execute();
    return $stmt;
}

function prepare_static(PDO $pdo)
{
    // ok: vygl.php.pdo-mysqli.pdo-prepare-tainted-string
    $stmt = $pdo->prepare("SELECT * FROM users WHERE id = ?");
    $stmt->execute([$_GET['id']]);
    return $stmt;
}

function pdo_mysqli_pdo_prepare_tainted_string_sql_argument_binding($db): void
{
    // tainted value passed as a bound parameter next to a constant statement
    // ok: vygl.php.pdo-mysqli.pdo-prepare-tainted-string
    $db->prepare('SELECT * FROM items WHERE id = ?', [$_GET['id']]);

    // ruleid: vygl.php.pdo-mysqli.pdo-prepare-tainted-string
    $db->prepare('SELECT * FROM items WHERE id = ' . $_GET['id'], []);
}

function pdo_mysqli_pdo_prepare_tainted_string_request_accessor_is_not_a_query(): string
{
    // Laravel's request()->query('x') reads a query-string value; it is not $pdo->query()
    // ok: vygl.php.pdo-mysqli.pdo-prepare-tainted-string
    $type = request()->query('type');

    return strtoupper($type);
}
