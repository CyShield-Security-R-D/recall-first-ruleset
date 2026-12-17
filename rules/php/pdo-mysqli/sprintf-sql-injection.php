<?php

function sprintf_pdo(PDO $pdo)
{
    $name = $_GET['name'];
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
