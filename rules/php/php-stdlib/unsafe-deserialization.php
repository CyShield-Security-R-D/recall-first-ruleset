<?php

function load_session(): void
{
    $raw = $_COOKIE['prefs'];

    // ruleid: vygl.php.php-stdlib.unsafe-deserialization
    $prefs = unserialize($raw);
    var_dump($prefs);
}

function load_state(): void
{
    // ruleid: vygl.php.php-stdlib.unsafe-deserialization
    $state = unserialize($_POST['state']);
    var_dump($state);
}

function safe_json(): void
{
    $raw = $_COOKIE['prefs'];

    // ok: vygl.php.php-stdlib.unsafe-deserialization
    $prefs = json_decode($raw, true);
    var_dump($prefs);
}

function safe_no_classes(): void
{
    $raw = $_POST['state'];

    // ok: vygl.php.php-stdlib.unsafe-deserialization
    $state = unserialize($raw, ["allowed_classes" => false]);
    var_dump($state);
}
