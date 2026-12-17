<?php

function dsn_from_get()
{
    $host = $_GET['host'];

    // ruleid: vygl.php.pdo-mysqli.pdo-dsn-tainted
    return new PDO("mysql:host=" . $host . ";dbname=app", "user", getenv('DB_PASSWORD'));
}

function dsn_from_post()
{
    $db = $_POST['db'];

    // ruleid: vygl.php.pdo-mysqli.pdo-dsn-tainted
    return new PDO("mysql:host=localhost;dbname=$db");
}

function dsn_static()
{
    // ok: vygl.php.pdo-mysqli.pdo-dsn-tainted
    return new PDO("mysql:host=localhost;dbname=app", "user", getenv('DB_PASSWORD'));
}

function dsn_from_config()
{
    $host = getenv('DB_HOST');

    // ok: vygl.php.pdo-mysqli.pdo-dsn-tainted
    return new PDO("mysql:host=" . $host . ";dbname=app", "user", getenv('DB_PASSWORD'));
}
