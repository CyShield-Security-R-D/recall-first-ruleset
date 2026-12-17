<?php

// ruleid: vygl.php.wordpress.missing-capability-check
function mysite_ajax_delete_post(): void
{
    check_ajax_referer('mysite_delete', 'nonce');
    $post_id = absint($_POST['post_id']);
    wp_delete_post($post_id, true);
    wp_die();
}

// ruleid: vygl.php.wordpress.missing-capability-check
function mysite_save_global_option(): void
{
    $val = sanitize_text_field($_POST['value']);
    update_option('mysite_global', $val);
}

function mysite_ajax_delete_post_safe(): void
{
    if (!current_user_can('delete_posts')) {
        wp_die('forbidden');
    }
    check_ajax_referer('mysite_delete', 'nonce');
    $post_id = absint($_POST['post_id']);
    // ok: vygl.php.wordpress.missing-capability-check
    wp_delete_post($post_id, true);
    wp_die();
}

function mysite_save_global_option_safe(): void
{
    if (!current_user_can('manage_options')) {
        return;
    }
    $val = sanitize_text_field($_POST['value']);
    // ok: vygl.php.wordpress.missing-capability-check
    update_option('mysite_global', $val);
}
