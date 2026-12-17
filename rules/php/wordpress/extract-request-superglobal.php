<?php

function wp_handle_form(): void
{
    // ruleid: vygl.php.wordpress.extract-request-superglobal
    extract($_POST);

    save_widget($title, $content);
}

function wp_handle_query(): void
{
    // ruleid: vygl.php.wordpress.extract-request-superglobal
    extract($_GET, EXTR_OVERWRITE);
}

function wp_handle_args(): void
{
    // ruleid: vygl.php.wordpress.extract-request-superglobal
    extract(wp_parse_args($_REQUEST, ['page' => 1]));
}

function wp_handle_form_safe(): void
{
    $title = sanitize_text_field($_POST['title'] ?? '');
    $content = wp_kses_post($_POST['content'] ?? '');

    // ok: vygl.php.wordpress.extract-request-superglobal
    save_widget($title, $content);
}

function wp_handle_defaults_safe(array $atts): array
{
    // ok: vygl.php.wordpress.extract-request-superglobal
    return shortcode_atts(['size' => 'medium'], $atts);
}
