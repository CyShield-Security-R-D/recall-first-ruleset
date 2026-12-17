<?php

function register(string $password): string
{
    // ruleid: vygl.php.php-stdlib.weak-password-hash
    $hash = md5($password);
    return $hash;
}

function legacy_login(string $passwd): string
{
    // ruleid: vygl.php.php-stdlib.weak-password-hash
    return sha1($passwd);
}

function store_secret(string $userSecret): string
{
    // ruleid: vygl.php.php-stdlib.weak-password-hash
    return hash("sha256", $userSecret);
}

function safe_hash(string $password): string
{
    // ok: vygl.php.php-stdlib.weak-password-hash
    return password_hash($password, PASSWORD_DEFAULT);
}

function file_checksum(string $contents): string
{
    // ok: vygl.php.php-stdlib.weak-password-hash
    return md5($contents);
}
