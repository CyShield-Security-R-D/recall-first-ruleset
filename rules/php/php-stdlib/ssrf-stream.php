<?php

// ---- file_get_contents ----

function fetch_file_get_contents(): void
{
    $url = $_GET['url'];

    // ruleid: vygl.php.php-stdlib.ssrf-stream
    $body = file_get_contents($url);
    echo htmlspecialchars($body);
}

// ---- fopen ----

function fetch_fopen(): void
{
    $target = $_POST['target'];

    // ruleid: vygl.php.php-stdlib.ssrf-stream
    $fh = fopen($target, 'r');
    fpassthru($fh);
}

// ---- readfile ----

function proxy_readfile(): void
{
    $url = $_REQUEST['src'];

    // ruleid: vygl.php.php-stdlib.ssrf-stream
    readfile($url);
}

// ---- file() ----

function fetch_file(): void
{
    $url = $_GET['feed'];

    // ruleid: vygl.php.php-stdlib.ssrf-stream
    $lines = file($url);
}

// ---- get_headers ----

function check_headers(): void
{
    $url = $_GET['u'];

    // ruleid: vygl.php.php-stdlib.ssrf-stream
    $headers = get_headers($url);
}

// ---- copy (remote-to-local) ----

function remote_copy(): void
{
    $src = $_POST['src'];

    // ruleid: vygl.php.php-stdlib.ssrf-stream
    copy($src, '/tmp/dl.jpg');
}

// ---- getimagesize ----

function check_image(): void
{
    $url = $_GET['img'];

    // ruleid: vygl.php.php-stdlib.ssrf-stream
    $info = getimagesize($url);
}

// ---- fsockopen ----

function raw_socket(): void
{
    $host = $_GET['host'];

    // ruleid: vygl.php.php-stdlib.ssrf-stream
    $sock = fsockopen($host, 80);
}

// ---- pfsockopen ----

function persistent_socket(): void
{
    $host = $_POST['host'];

    // ruleid: vygl.php.php-stdlib.ssrf-stream
    $sock = pfsockopen($host, 443);
}

// ---- stream_socket_client ----

function stream_client(): void
{
    $remote = $_GET['remote'];

    // ruleid: vygl.php.php-stdlib.ssrf-stream
    $ctx = stream_socket_client($remote, $errno, $errstr);
}

// ---- socket_connect ----

function raw_tcp(): void
{
    $host = $_GET['host'];
    $sock = socket_create(AF_INET, SOCK_STREAM, SOL_TCP);

    // ruleid: vygl.php.php-stdlib.ssrf-stream
    socket_connect($sock, $host, 80);
}

// ---- safe: constant URL ----

function safe_static_fetch(): void
{
    // ok: vygl.php.php-stdlib.ssrf-stream
    $body = file_get_contents('https://api.example.com/status');
}

// ---- safe: constant URL ----

function safe_constant_fetch(): void
{
    // ok: vygl.php.php-stdlib.ssrf-stream
    $body = file_get_contents('https://feeds.example.com/1.xml');
}
