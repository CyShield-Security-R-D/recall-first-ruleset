<?php

function set_pref_cookie(): void
{
    $lang = $_GET['lang'];

    // ruleid: vygl.php.php-stdlib.header-crlf-injection
    setcookie('lang', $lang);
}

function echo_custom_header(): void
{
    // ruleid: vygl.php.php-stdlib.header-crlf-injection
    header("X-Custom: " . $_REQUEST['tag']);
}

function safe_encoded_cookie(): void
{
    $lang = urlencode($_GET['lang']);

    // ok: vygl.php.php-stdlib.header-crlf-injection
    setcookie('lang', $lang);
}

function safe_static_header(): void
{
    // ok: vygl.php.php-stdlib.header-crlf-injection
    header("X-Frame-Options: DENY");
}
