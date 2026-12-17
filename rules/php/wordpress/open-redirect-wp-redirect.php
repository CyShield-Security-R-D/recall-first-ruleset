<?php

function wp_after_login(): void
{
    $next = $_GET['redirect_to'];

    // ruleid: vygl.php.wordpress.open-redirect-wp-redirect
    wp_redirect($next);
    exit;
}

// Set by the web server, not by the client.
function wp_after_loginServerSetKey(): void
{
    $next = $_SERVER['DOCUMENT_ROOT'];

    // ok: vygl.php.wordpress.open-redirect-wp-redirect
    wp_redirect($next);
    exit;
}

// A request header is client input.
function wp_after_loginClientHeaderKey(): void
{
    $next = $_SERVER['HTTP_X_ORIGINAL_URL'];

    // ruleid: vygl.php.wordpress.open-redirect-wp-redirect
    wp_redirect($next);
    exit;
}

function wp_after_save(): void
{
    // ruleid: vygl.php.wordpress.open-redirect-wp-redirect
    wp_redirect($_REQUEST['return'], 302);
    exit;
}

function wp_after_login_safe(): void
{
    $next = $_GET['redirect_to'];

    // ok: vygl.php.wordpress.open-redirect-wp-redirect
    wp_safe_redirect($next);
    exit;
}

function wp_after_save_validated(): void
{
    $next = wp_validate_redirect($_REQUEST['return'], home_url());

    // ok: vygl.php.wordpress.open-redirect-wp-redirect
    wp_redirect($next);
    exit;
}
