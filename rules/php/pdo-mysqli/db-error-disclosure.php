<?php

function mysqli_err_proc($conn)
{
    $res = mysqli_query($conn, "SELECT * FROM users");
    if (!$res) {
        // ruleid: vygl.php.pdo-mysqli.db-error-disclosure
        echo "Query failed: " . mysqli_error($conn);
    }
}

function mysqli_err_oo($conn)
{
    if ($conn->connect_error) {
        // ruleid: vygl.php.pdo-mysqli.db-error-disclosure
        die("DB error: " . $conn->connect_error);
    }
}

function mysqli_err_prop($conn)
{
    $conn->query("SELECT 1");
    // ruleid: vygl.php.pdo-mysqli.db-error-disclosure
    echo $conn->error;
}

function pdo_err(PDO $pdo)
{
    $stmt = $pdo->query("SELECT 1");
    $info = $stmt->errorInfo();
    // ruleid: vygl.php.pdo-mysqli.db-error-disclosure
    printf("DB error: %s", $info[2]);
}

function mysqli_err_logged($conn)
{
    $res = mysqli_query($conn, "SELECT * FROM users");
    if (!$res) {
        error_log(mysqli_error($conn));
        // ok: vygl.php.pdo-mysqli.db-error-disclosure
        echo "An error occurred. Please try again later.";
    }
}
