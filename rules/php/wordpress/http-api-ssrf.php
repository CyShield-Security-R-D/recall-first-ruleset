<?php

function wp_fetch_feed(): void
{
    $url = $_GET['feed_url'];

    // ruleid: vygl.php.wordpress.http-api-ssrf
    $response = wp_remote_get($url);
}

// Set by the web server, not by the client.
function wp_fetch_feedServerSetKey(): void
{
    $url = $_SERVER['DOCUMENT_ROOT'];

    // ok: vygl.php.wordpress.http-api-ssrf
    $response = wp_remote_get($url);
}

// A request header is client input.
function wp_fetch_feedClientHeaderKey(): void
{
    $url = $_SERVER['HTTP_X_ORIGINAL_URL'];

    // ruleid: vygl.php.wordpress.http-api-ssrf
    $response = wp_remote_get($url);
}

function wp_proxy_post(): void
{
    // ruleid: vygl.php.wordpress.http-api-ssrf
    wp_remote_post($_POST['endpoint'], ['body' => 'ping']);
}

function wp_check_url(): void
{
    $target = $_REQUEST['target'];

    // ruleid: vygl.php.wordpress.http-api-ssrf
    wp_remote_head($target);
}

function wp_remote_request_tainted(): void
{
    $url = $_GET['url'];

    // ruleid: vygl.php.wordpress.http-api-ssrf
    wp_remote_request($url, ['method' => 'GET']);
}

function wp_safe_get_still_tainted(): void
{
    // ruleid: vygl.php.wordpress.http-api-ssrf
    wp_safe_remote_get($_GET['src']);
}

function wp_safe_post_still_tainted(): void
{
    $url = $_POST['webhook_url'];

    // ruleid: vygl.php.wordpress.http-api-ssrf
    wp_safe_remote_post($url, ['body' => ['event' => 'ping']]);
}

function wp_fetch_via_server_header(): void
{
    $url = $_SERVER['HTTP_X_CALLBACK_URL'];

    // ruleid: vygl.php.wordpress.http-api-ssrf
    wp_remote_get($url);
}

function wp_fetch_query_var(): void
{
    $url = get_query_var('feed_url');

    // ruleid: vygl.php.wordpress.http-api-ssrf
    wp_remote_get($url);
}

function wp_fetch_fixed(): void
{
    // ok: vygl.php.wordpress.http-api-ssrf
    $response = wp_remote_get('https://api.example.com/status');
}

function ssrfq_http_api_ssrf_query_value_only(): void
{
    $base = 'https://api.example.com/v1/items';

    // ok: vygl.php.wordpress.http-api-ssrf
    $r = wp_remote_get("{$base}?item={$_REQUEST['item']}");

    // ok: vygl.php.wordpress.http-api-ssrf
    $r = wp_remote_get($base . "?id=" . $_GET['id']);

    // ok: vygl.php.wordpress.http-api-ssrf
    $r = wp_remote_get($base . "/" . rawurlencode($_GET['name']));

    $id = $_GET['id'];
    // ok: vygl.php.wordpress.http-api-ssrf
    $r = wp_remote_get("https://api.example.com/v1/items?page=1&id=$id");
}

function ssrfq_http_api_ssrf_tainted_base_with_query(): void
{
    // ruleid: vygl.php.wordpress.http-api-ssrf
    $r = wp_remote_get($_GET['endpoint'] . "?id=" . $_GET['id']);

    // ruleid: vygl.php.wordpress.http-api-ssrf
    $r = wp_remote_get("http://{$_GET['host']}/status?verbose=1");
}

function wordpress_http_api_ssrf_fixed_destination_tainted_payload($client, $handles): void
{
    // the destination is fixed; only the payload / options / handle comes from the request
    // ok: vygl.php.wordpress.http-api-ssrf
    $r1 = wp_remote_post('https://api.example.com/hook', ['body' => $_POST['payload']]);

    // ruleid: vygl.php.wordpress.http-api-ssrf
    $r2 = wp_remote_post($_POST['hook'], ['body' => 'ping']);
}
