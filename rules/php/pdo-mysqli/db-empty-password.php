<?php

function pdo_empty_pass()
{
    // ruleid: vygl.php.pdo-mysqli.db-empty-password
    return new PDO("mysql:host=localhost;dbname=app", "root", "");
}

function mysqli_empty_pass_oo()
{
    // ruleid: vygl.php.pdo-mysqli.db-empty-password
    return new mysqli("localhost", "root", "", "app");
}

function mysqli_empty_pass_proc()
{
    // ruleid: vygl.php.pdo-mysqli.db-empty-password
    return mysqli_connect("localhost", "root", "", "app");
}

function pdo_with_pass()
{
    // ok: vygl.php.pdo-mysqli.db-empty-password
    return new PDO("mysql:host=localhost;dbname=app", "root", getenv('DB_PASSWORD'));
}

function mysqli_with_pass()
{
    // ok: vygl.php.pdo-mysqli.db-empty-password
    return mysqli_connect("localhost", "root", getenv('DB_PASSWORD'), "app");
}
