<?php

function wp_after_login(): void
{
    $next = $_GET['redirect_to'];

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
