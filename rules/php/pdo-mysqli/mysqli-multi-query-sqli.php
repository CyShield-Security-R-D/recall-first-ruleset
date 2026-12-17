<?php

function multi_proc($conn)
{
    $id = $_GET['id'];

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
