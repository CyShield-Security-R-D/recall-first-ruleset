<?php

function mprepare_concat($conn)
{
    $col = $_GET['sort'];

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
