<?php

function fetch_url(): void
{
    $url = $_GET['url'];

    // ruleid: vygl.php.php-stdlib.ssrf-curl
    $ch = curl_init($url);
    curl_exec($ch);
    curl_close($ch);
}

// Set by the web server, not by the client.
function fetch_urlServerSetKey(): void
{
    $url = $_SERVER['DOCUMENT_ROOT'];

    // ok: vygl.php.php-stdlib.ssrf-curl
    $ch = curl_init($url);
    curl_exec($ch);
    curl_close($ch);
}

// A request header is client input.
function fetch_urlClientHeaderKey(): void
{
    $url = $_SERVER['HTTP_X_ORIGINAL_URL'];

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

function ssrfq_ssrf_curl_query_value_only(): void
{
    $base = 'https://api.example.com/v1/items';

    // ok: vygl.php.php-stdlib.ssrf-curl
    $ch = curl_init("{$base}?item={$_REQUEST['item']}");

    // ok: vygl.php.php-stdlib.ssrf-curl
    $ch = curl_init($base . "?id=" . $_GET['id']);

    // ok: vygl.php.php-stdlib.ssrf-curl
    $ch = curl_init($base . "/" . rawurlencode($_GET['name']));

    $id = $_GET['id'];
    // ok: vygl.php.php-stdlib.ssrf-curl
    $ch = curl_init("https://api.example.com/v1/items?page=1&id=$id");
}

function ssrfq_ssrf_curl_tainted_base_with_query(): void
{
    // ruleid: vygl.php.php-stdlib.ssrf-curl
    $ch = curl_init($_GET['endpoint'] . "?id=" . $_GET['id']);

    // ruleid: vygl.php.php-stdlib.ssrf-curl
    $ch = curl_init("http://{$_GET['host']}/status?verbose=1");
}

function php_stdlib_ssrf_curl_fixed_destination_tainted_payload($client, $handles): void
{
    // the destination is fixed; only the payload / options / handle comes from the request
    // ok: vygl.php.php-stdlib.ssrf-curl
    $r1 = curl_setopt($handles[$_POST['slot']], CURLOPT_URL, 'https://api.example.com/hook');

    // ruleid: vygl.php.php-stdlib.ssrf-curl
    $r2 = curl_setopt($handles[0], CURLOPT_URL, $_POST['hook']);
}
