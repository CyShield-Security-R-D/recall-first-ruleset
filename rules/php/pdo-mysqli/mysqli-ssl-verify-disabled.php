<?php

function connect_no_verify_option()
{
    $conn = mysqli_init();

    // ruleid: vygl.php.pdo-mysqli.mysqli-ssl-verify-disabled
    $conn->options(MYSQLI_OPT_SSL_VERIFY_SERVER_CERT, false);

    $conn->real_connect("db.example.com", "user", getenv('DB_PASSWORD'), "app");
    return $conn;
}

function connect_no_verify_proc()
{
    $conn = mysqli_init();

    // ruleid: vygl.php.pdo-mysqli.mysqli-ssl-verify-disabled
    mysqli_options($conn, MYSQLI_OPT_SSL_VERIFY_SERVER_CERT, false);

    return $conn;
}

function connect_no_verify_flag()
{
    $conn = mysqli_init();
    $conn->ssl_set("/etc/ssl/client-key.pem", "/etc/ssl/client-cert.pem", "/etc/ssl/ca.pem", null, null);

    // ruleid: vygl.php.pdo-mysqli.mysqli-ssl-verify-disabled
    $conn->real_connect("db.example.com", "user", getenv('DB_PASSWORD'), "app", 3306, null, MYSQLI_CLIENT_SSL_DONT_VERIFY_SERVER_CERT);

    return $conn;
}

function connect_verified()
{
    $conn = mysqli_init();
    $conn->ssl_set("/etc/ssl/client-key.pem", "/etc/ssl/client-cert.pem", "/etc/ssl/ca.pem", null, null);

    // ok: vygl.php.pdo-mysqli.mysqli-ssl-verify-disabled
    $conn->real_connect("db.example.com", "user", getenv('DB_PASSWORD'), "app", 3306, null, MYSQLI_CLIENT_SSL);

    return $conn;
}
