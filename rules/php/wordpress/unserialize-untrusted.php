<?php

function wp_restore_state(): void
{
    $state = $_COOKIE['wp_state'];

    // ruleid: vygl.php.wordpress.unserialize-untrusted
    $data = unserialize($state);
}

function wp_import_cart(): void
{
    // ruleid: vygl.php.wordpress.unserialize-untrusted
    $cart = maybe_unserialize($_POST['cart']);
}

function wp_load_prefs(): void
{
    $raw = $_REQUEST['prefs'];

    // ruleid: vygl.php.wordpress.unserialize-untrusted
    $prefs = unserialize($raw);
}

function wp_restore_state_safe(): void
{
    $state = $_COOKIE['wp_state'];

    // ok: vygl.php.wordpress.unserialize-untrusted
    $data = json_decode($state, true);
}

function wp_read_meta_safe(int $post_id): void
{
    // ok: vygl.php.wordpress.unserialize-untrusted
    $stored = maybe_unserialize(get_post_meta($post_id, 'config', true));
}
