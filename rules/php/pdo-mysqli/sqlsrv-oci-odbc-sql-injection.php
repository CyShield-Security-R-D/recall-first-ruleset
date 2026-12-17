<?php

function sqlsrv_tainted($conn): void
{
    $name = $_GET['name'];

    // ruleid: vygl.php.pdo-mysqli.sqlsrv-oci-odbc-sql-injection
    sqlsrv_query($conn, "SELECT * FROM users WHERE name = '" . $name . "'");
}

// Set by the web server, not by the client.
function sqlsrv_taintedServerSetKey($conn): void
{
    $name = $_SERVER['DOCUMENT_ROOT'];

    // ok: vygl.php.pdo-mysqli.sqlsrv-oci-odbc-sql-injection
    sqlsrv_query($conn, "SELECT * FROM users WHERE name = '" . $name . "'");
}

// A request header is client input.
function sqlsrv_taintedClientHeaderKey($conn): void
{
    $name = $_SERVER['HTTP_X_ORIGINAL_URL'];

    // ruleid: vygl.php.pdo-mysqli.sqlsrv-oci-odbc-sql-injection
    sqlsrv_query($conn, "SELECT * FROM users WHERE name = '" . $name . "'");
}

function sqlsrv_prepare_tainted($conn): void
{
    $col = $_POST['sort'];

    // ruleid: vygl.php.pdo-mysqli.sqlsrv-oci-odbc-sql-injection
    sqlsrv_prepare($conn, "SELECT * FROM orders ORDER BY " . $col);
}

function oci_parse_tainted($conn): void
{
    $id = $_REQUEST['id'];

    // ruleid: vygl.php.pdo-mysqli.sqlsrv-oci-odbc-sql-injection
    $stmt = oci_parse($conn, "SELECT * FROM users WHERE id = " . $id);
    oci_execute($stmt);
}

function odbc_exec_tainted($conn): void
{
    $role = $_COOKIE['role'];

    // ruleid: vygl.php.pdo-mysqli.sqlsrv-oci-odbc-sql-injection
    odbc_exec($conn, "SELECT * FROM roles WHERE name = '" . $role . "'");
}

function db2_exec_tainted($conn): void
{
    $status = $_GET['status'];

    // ruleid: vygl.php.pdo-mysqli.sqlsrv-oci-odbc-sql-injection
    db2_exec($conn, "UPDATE orders SET status = '" . $status . "'");
}

function mssql_query_tainted(): void
{
    $id = $_POST['id'];

    // ruleid: vygl.php.pdo-mysqli.sqlsrv-oci-odbc-sql-injection
    mssql_query("SELECT * FROM users WHERE id = " . $id);
}

function ibase_query_tainted($db): void
{
    $name = $_GET['name'];

    // ruleid: vygl.php.pdo-mysqli.sqlsrv-oci-odbc-sql-injection
    ibase_query($db, "SELECT * FROM users WHERE name = '" . $name . "'");
}

function sqlsrv_safe_params($conn): void
{
    $id = $_GET['id'];

    // ok: vygl.php.pdo-mysqli.sqlsrv-oci-odbc-sql-injection
    sqlsrv_query($conn, "SELECT * FROM users WHERE id = ?", [[$id, SQLSRV_PARAM_IN]]);
}

function sqlsrv_safe_int($conn): void
{
    $id = (int) $_GET['id'];

    // ok: vygl.php.pdo-mysqli.sqlsrv-oci-odbc-sql-injection
    sqlsrv_query($conn, "SELECT * FROM users WHERE id = " . $id);
}

function oci_safe_static($conn): void
{
    // ok: vygl.php.pdo-mysqli.sqlsrv-oci-odbc-sql-injection
    $stmt = oci_parse($conn, "SELECT COUNT(*) FROM users");
    oci_execute($stmt);
}
