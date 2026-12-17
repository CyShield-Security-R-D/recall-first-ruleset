<?php

function wp_fetch_feed(): void
{
    $url = $_GET['feed_url'];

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
