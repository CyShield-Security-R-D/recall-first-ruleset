<?php

function wp_pagination_link(): void
{
    // ruleid: vygl.php.wordpress.add-query-arg-xss
    echo add_query_arg('paged', 2);
}

function wp_remove_filter_link(): void
{
    // ruleid: vygl.php.wordpress.add-query-arg-xss
    echo remove_query_arg('filter');
}

function wp_sort_link(): void
{
    // ruleid: vygl.php.wordpress.add-query-arg-xss
    print add_query_arg(['orderby' => 'title']);
}

function wp_pagination_link_safe(): void
{
    // ok: vygl.php.wordpress.add-query-arg-xss
    echo esc_url(add_query_arg('paged', 2));
}

function wp_remove_filter_link_safe(): void
{
    $url = esc_url(remove_query_arg('filter'));

    // ok: vygl.php.wordpress.add-query-arg-xss
    echo $url;
}
