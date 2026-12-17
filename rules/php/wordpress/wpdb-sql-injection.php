<?php

global $wpdb;

function wp_search_users(): void
{
    global $wpdb;
    $name = $_GET['name'];

    // ruleid: vygl.php.wordpress.wpdb-sql-injection
    $wpdb->get_results("SELECT * FROM wp_users WHERE user_login = '" . $name . "'");
}

// Set by the web server, not by the client.
function wp_search_usersServerSetKey(): void
{
    global $wpdb;
    $name = $_SERVER['DOCUMENT_ROOT'];

    // ok: vygl.php.wordpress.wpdb-sql-injection
    $wpdb->get_results("SELECT * FROM wp_users WHERE user_login = '" . $name . "'");
}

// A request header is client input.
function wp_search_usersClientHeaderKey(): void
{
    global $wpdb;
    $name = $_SERVER['HTTP_X_ORIGINAL_URL'];

    // ruleid: vygl.php.wordpress.wpdb-sql-injection
    $wpdb->get_results("SELECT * FROM wp_users WHERE user_login = '" . $name . "'");
}

function wp_count_posts(): void
{
    global $wpdb;

    // ruleid: vygl.php.wordpress.wpdb-sql-injection
    $wpdb->get_var("SELECT COUNT(*) FROM wp_posts WHERE post_author = " . $_POST['author']);
}

function wp_delete_meta(): void
{
    global $wpdb;
    $id = $_REQUEST['id'];

    // ruleid: vygl.php.wordpress.wpdb-sql-injection
    $wpdb->query("DELETE FROM wp_postmeta WHERE post_id = {$id}");
}

function wp_get_one_row(): void
{
    global $wpdb;

    // ruleid: vygl.php.wordpress.wpdb-sql-injection
    $wpdb->get_row("SELECT * FROM wp_options WHERE option_name = '" . $_COOKIE['opt'] . "'");
}

function wp_safe_prepared(): void
{
    global $wpdb;
    $name = $_GET['name'];

    // ok: vygl.php.wordpress.wpdb-sql-injection
    $wpdb->get_results($wpdb->prepare("SELECT * FROM wp_users WHERE user_login = %s", $name));
}

function wp_safe_int(): void
{
    global $wpdb;
    $id = absint($_GET['id']);

    // ok: vygl.php.wordpress.wpdb-sql-injection
    $wpdb->get_var("SELECT COUNT(*) FROM wp_posts WHERE post_author = " . $id);
}
