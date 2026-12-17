<?php

function render_bio(int $user_id): void
{
    $bio = get_user_meta($user_id, 'bio', true);

    // ruleid: vygl.php.wordpress.post-meta-stored-xss
    echo "<p>" . $bio . "</p>";
}

function render_custom_title(int $post_id): void
{
    $title = get_post_meta($post_id, 'custom_title', true);

    // ruleid: vygl.php.wordpress.post-meta-stored-xss
    printf("<h2>%s</h2>", $title);
}

function render_site_name(): void
{
    $name = get_option('blogname');

    // ruleid: vygl.php.wordpress.post-meta-stored-xss
    echo $name;
}

function render_term_description(int $term_id): void
{
    $desc = get_term_meta($term_id, 'long_description', true);

    // ruleid: vygl.php.wordpress.post-meta-stored-xss
    print($desc);
}

function render_comment_rating(int $comment_id): void
{
    $rating = get_comment_meta($comment_id, 'rating', true);

    // ruleid: vygl.php.wordpress.post-meta-stored-xss
    echo "<span class=\"rating\">" . $rating . "</span>";
}

function render_bio_safe(int $user_id): void
{
    $bio = get_user_meta($user_id, 'bio', true);

    // ok: vygl.php.wordpress.post-meta-stored-xss
    echo "<p>" . esc_html($bio) . "</p>";
}

function render_custom_title_safe(int $post_id): void
{
    $title = get_post_meta($post_id, 'custom_title', true);

    // ok: vygl.php.wordpress.post-meta-stored-xss
    printf("<h2>%s</h2>", esc_html($title));
}

function render_post_count(): void
{
    $count = get_option('post_count');

    // ok: vygl.php.wordpress.post-meta-stored-xss
    echo absint($count);
}
