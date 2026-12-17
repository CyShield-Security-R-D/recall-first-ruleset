<?php

function pdo_emulate_setattr()
{
    $pdo = new PDO("mysql:host=localhost;dbname=app", "root", getenv('DB_PASSWORD'));

    // ruleid: vygl.php.pdo-mysqli.pdo-emulated-prepares-enabled
    $pdo->setAttribute(PDO::ATTR_EMULATE_PREPARES, true);

    return $pdo;
}

function pdo_emulate_options()
{
    // ruleid: vygl.php.pdo-mysqli.pdo-emulated-prepares-enabled
    return new PDO("mysql:host=localhost;dbname=app;charset=utf8mb4", "root", getenv('DB_PASSWORD'), [
        PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
        PDO::ATTR_EMULATE_PREPARES => true,
    ]);
}

function pdo_native_setattr()
{
    $pdo = new PDO("mysql:host=localhost;dbname=app", "root", getenv('DB_PASSWORD'));

    // ok: vygl.php.pdo-mysqli.pdo-emulated-prepares-enabled
    $pdo->setAttribute(PDO::ATTR_EMULATE_PREPARES, false);

    return $pdo;
}

function pdo_native_options()
{
    // ok: vygl.php.pdo-mysqli.pdo-emulated-prepares-enabled
    return new PDO("mysql:host=localhost;dbname=app;charset=utf8mb4", "root", getenv('DB_PASSWORD'), [
        PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
        PDO::ATTR_EMULATE_PREPARES => false,
    ]);
}
