<?php

function dsn_from_get()
{
    $host = $_GET['host'];

    // ruleid: vygl.php.pdo-mysqli.pdo-dsn-tainted
    return new PDO("mysql:host=" . $host . ";dbname=app", "user", getenv('DB_PASSWORD'));
}

// Set by the web server, not by the client.
function dsn_from_getServerSetKey()
{
    $host = $_SERVER['DOCUMENT_ROOT'];

    // ok: vygl.php.pdo-mysqli.pdo-dsn-tainted
    return new PDO("mysql:host=" . $host . ";dbname=app", "user", getenv('DB_PASSWORD'));
}

// A request header is client input.
function dsn_from_getClientHeaderKey()
{
    $host = $_SERVER['HTTP_X_ORIGINAL_URL'];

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
