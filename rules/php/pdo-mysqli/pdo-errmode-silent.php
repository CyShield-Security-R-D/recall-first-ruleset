<?php

function pdo_silent_setattr()
{
    $pdo = new PDO("mysql:host=localhost;dbname=app", "root", getenv('DB_PASSWORD'));

    // ruleid: vygl.php.pdo-mysqli.pdo-errmode-silent
    $pdo->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_SILENT);

    return $pdo;
}

function pdo_silent_options()
{
    // ruleid: vygl.php.pdo-mysqli.pdo-errmode-silent
    return new PDO("mysql:host=localhost;dbname=app", "root", getenv('DB_PASSWORD'), [
        PDO::ATTR_ERRMODE => PDO::ERRMODE_SILENT,
    ]);
}

function pdo_exception_setattr()
{
    $pdo = new PDO("mysql:host=localhost;dbname=app", "root", getenv('DB_PASSWORD'));

    // ok: vygl.php.pdo-mysqli.pdo-errmode-silent
    $pdo->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);

    return $pdo;
}

function pdo_exception_options()
{
    // ok: vygl.php.pdo-mysqli.pdo-errmode-silent
    return new PDO("mysql:host=localhost;dbname=app", "root", getenv('DB_PASSWORD'), [
        PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
    ]);
}
