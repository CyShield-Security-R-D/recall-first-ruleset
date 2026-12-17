<?php

function mysqli_proc($conn)
{
    $id = $_GET['id'];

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
