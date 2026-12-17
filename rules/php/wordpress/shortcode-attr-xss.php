<?php

function mysite_button_shortcode($atts): string
{
    $atts = shortcode_atts(['label' => 'Click', 'url' => '#'], $atts);

    // ruleid: vygl.php.wordpress.shortcode-attr-xss
    echo '<a class="btn">' . $atts['label'] . '</a>';
    return '';
}

function mysite_widget_render($instance): void
{
    // ruleid: vygl.php.wordpress.shortcode-attr-xss
    printf('<h3>%s</h3>', $instance['title']);
}

function mysite_box_shortcode($args): void
{
    // ruleid: vygl.php.wordpress.shortcode-attr-xss
    echo $args['heading'];
}

function mysite_widget_vprintf($instance): void
{
    // ruleid: vygl.php.wordpress.shortcode-attr-xss
    vprintf('<p>%s</p>', [$instance['body']]);
}

function mysite_die_msg($atts): void
{
    // ruleid: vygl.php.wordpress.shortcode-attr-xss
    wp_die($atts['error_msg']);
}

function mysite_button_shortcode_safe($atts): string
{
    $atts = shortcode_atts(['label' => 'Click', 'url' => '#'], $atts);

    // ok: vygl.php.wordpress.shortcode-attr-xss
    echo '<a href="' . esc_url($atts['url']) . '">' . esc_html($atts['label']) . '</a>';
    return '';
}

function mysite_widget_render_safe($instance): void
{
    // ok: vygl.php.wordpress.shortcode-attr-xss
    printf('<h3>%s</h3>', esc_html($instance['title']));
}

function mysite_box_safe($args): void
{
    // ok: vygl.php.wordpress.shortcode-attr-xss
    echo esc_attr($args['heading']);
}
