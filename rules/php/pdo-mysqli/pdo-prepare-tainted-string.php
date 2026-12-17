<?php

function prepare_concat(PDO $pdo)
{
    $col = $_GET['sort'];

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
