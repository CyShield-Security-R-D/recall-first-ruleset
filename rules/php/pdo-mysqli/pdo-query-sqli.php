<?php

function pdo_get(PDO $pdo)
{
    $id = $_GET['id'];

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
