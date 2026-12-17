<?php

function connect_pdo()
{
    // ruleid: vygl.php.pdo-mysqli.hardcoded-db-credentials
    return new PDO("mysql:host=localhost;dbname=app", "root", "S3cr3tP@ss");
}

function connect_mysqli_oo()
{
    // ruleid: vygl.php.pdo-mysqli.hardcoded-db-credentials
    return new mysqli("localhost", "root", "hunter2pass", "app");
}

function connect_mysqli_proc()
{
    // ruleid: vygl.php.pdo-mysqli.hardcoded-db-credentials
    return mysqli_connect("localhost", "app_user", "Pr0dPassword!", "app");
}

function connect_pdo_env()
{
    // ok: vygl.php.pdo-mysqli.hardcoded-db-credentials
    return new PDO("mysql:host=localhost;dbname=app", "root", getenv('DB_PASSWORD'));
}

function connect_mysqli_env()
{
    // ok: vygl.php.pdo-mysqli.hardcoded-db-credentials
    return mysqli_connect("localhost", "app_user", $_ENV['DB_PASSWORD'], "app");
}

function connect_pdo_empty()
{
    // ok: vygl.php.pdo-mysqli.hardcoded-db-credentials
    return new PDO("mysql:host=localhost;dbname=app", "root", "");
}
