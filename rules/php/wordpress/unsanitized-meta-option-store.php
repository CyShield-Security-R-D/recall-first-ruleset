<?php

function wp_save_settings(): void
{
    // ruleid: vygl.php.wordpress.unsanitized-meta-option-store
    update_option('mysite_tagline', $_POST['tagline']);
}

function wp_save_meta(int $post_id): void
{
    $color = $_REQUEST['color'];

    // ruleid: vygl.php.wordpress.unsanitized-meta-option-store
    update_post_meta($post_id, 'accent_color', $color);
}

function wp_save_user(int $user_id): void
{
    // ruleid: vygl.php.wordpress.unsanitized-meta-option-store
    update_user_meta($user_id, 'bio', $_POST['bio']);
}

function wp_add_opt(): void
{
    // ruleid: vygl.php.wordpress.unsanitized-meta-option-store
    add_option('mysite_key', $_GET['key'], '', 'yes');
}

function wp_save_settings_safe(): void
{
    $tagline = sanitize_text_field($_POST['tagline']);

    // ok: vygl.php.wordpress.unsanitized-meta-option-store
    update_option('mysite_tagline', $tagline);
}

function wp_save_meta_safe(int $post_id): void
{
    // ok: vygl.php.wordpress.unsanitized-meta-option-store
    update_post_meta($post_id, 'accent_color', sanitize_key($_REQUEST['color']));
}
