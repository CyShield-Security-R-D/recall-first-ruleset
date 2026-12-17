<?php

function fetch_url(): void
{
    $url = $_GET['url'];

    // ruleid: vygl.php.php-stdlib.ssrf-curl
    $ch = curl_init($url);
    curl_exec($ch);
    curl_close($ch);
}

function fetch_with_setopt(): void
{
    $ch = curl_init();

    // ruleid: vygl.php.php-stdlib.ssrf-curl
    curl_setopt($ch, CURLOPT_URL, $_POST['target']);
    curl_exec($ch);
    curl_close($ch);
}

function fetch_with_setopt_array(): void
{
    $ch = curl_init();

    // ruleid: vygl.php.php-stdlib.ssrf-curl
    curl_setopt_array($ch, [CURLOPT_URL => $_REQUEST['target'], CURLOPT_RETURNTRANSFER => true]);
    curl_exec($ch);
}

function fetch_from_cookie(): void
{
    $ch = curl_init();

    // ruleid: vygl.php.php-stdlib.ssrf-curl
    curl_setopt($ch, CURLOPT_URL, $_COOKIE['redirect_url']);
    curl_exec($ch);
}

function fetch_from_server_header(): void
{
    $ch = curl_init();

    // ruleid: vygl.php.php-stdlib.ssrf-curl
    curl_setopt($ch, CURLOPT_URL, $_SERVER['HTTP_X_WEBHOOK_URL']);
    curl_exec($ch);
}

function safe_allowlist(): void
{
    $url = match ($_GET['svc']) {
        'billing' => 'https://billing.example.com/data',
        'users'   => 'https://users.example.com/data',
        default   => 'https://api.example.com/data',
    };

    // ok: vygl.php.php-stdlib.ssrf-curl
    $ch = curl_init($url);
    curl_exec($ch);
    curl_close($ch);
}

function safe_static(): void
{
    // ok: vygl.php.php-stdlib.ssrf-curl
    $ch = curl_init("https://api.example.com/status");
    curl_exec($ch);
    curl_close($ch);
}
