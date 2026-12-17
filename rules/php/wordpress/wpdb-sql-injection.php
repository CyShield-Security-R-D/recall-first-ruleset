<?php

global $wpdb;

function wp_search_users(): void
{
    global $wpdb;
    $name = $_GET['name'];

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
