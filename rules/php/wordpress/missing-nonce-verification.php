<?php

// ruleid: vygl.php.wordpress.missing-nonce-verification
function mysite_save_settings_handler(): void
{
    $tagline = sanitize_text_field($_POST['tagline']);
    update_option('mysite_tagline', $tagline);
    wp_redirect(admin_url('options-general.php'));
}

// ruleid: vygl.php.wordpress.missing-nonce-verification
function mysite_ajax_update_meta(): void
{
    $post_id = absint($_REQUEST['post_id']);
    update_post_meta($post_id, 'featured', '1');
    wp_die();
}

function mysite_save_settings_safe(): void
{
    check_admin_referer('mysite_save_settings');
    $tagline = sanitize_text_field($_POST['tagline']);
    // ok: vygl.php.wordpress.missing-nonce-verification
    update_option('mysite_tagline', $tagline);
}

function mysite_ajax_update_meta_safe(): void
{
    check_ajax_referer('mysite_meta_nonce', 'nonce');
    $post_id = absint($_REQUEST['post_id']);
    // ok: vygl.php.wordpress.missing-nonce-verification
    update_post_meta($post_id, 'featured', '1');
    wp_die();
}
