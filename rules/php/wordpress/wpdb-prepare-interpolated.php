<?php

function wp_query_by_status(): void
{
    global $wpdb;
    $status = $_GET['status'];

    // ruleid: vygl.php.wordpress.wpdb-prepare-interpolated
    $wpdb->get_results($wpdb->prepare("SELECT * FROM wp_posts WHERE post_status = '" . $status . "'"));
}

function wp_query_by_column(): void
{
    global $wpdb;
    $col = $_REQUEST['orderby'];

    // ruleid: vygl.php.wordpress.wpdb-prepare-interpolated
    $wpdb->get_results($wpdb->prepare("SELECT * FROM wp_posts ORDER BY {$col} LIMIT %d", 10));
}

function wp_query_prefixed(): void
{
    global $wpdb;
    $author = $_GET['author'];

    // ruleid: vygl.php.wordpress.wpdb-prepare-interpolated
    $wpdb->get_results($wpdb->prepare("SELECT * FROM wp_posts WHERE post_author = $author"));
}

function wp_query_safe(): void
{
    global $wpdb;
    $status = $_GET['status'];

    // ok: vygl.php.wordpress.wpdb-prepare-interpolated
    $wpdb->get_results($wpdb->prepare("SELECT * FROM wp_posts WHERE post_status = %s", $status));
}
