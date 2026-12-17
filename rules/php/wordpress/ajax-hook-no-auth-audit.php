<?php
/**
 * Plugin Name: Recipe Ratings
 */

// ruleid: vygl.php.wordpress.ajax-hook-no-auth-audit
add_action('wp_ajax_nopriv_recipe_rate', 'recipe_ratings_submit');

// ruleid: vygl.php.wordpress.ajax-hook-no-auth-audit
add_action("wp_ajax_nopriv_recipe_export_votes", array('Recipe_Ratings_Admin', 'export_votes'), 10, 0);

// ruleid: vygl.php.wordpress.ajax-hook-no-auth-audit
add_action('wp_ajax_priv_recipe_reset', 'recipe_ratings_reset');

// ok: vygl.php.wordpress.ajax-hook-no-auth-audit
add_action('wp_ajax_recipe_moderate', 'recipe_ratings_moderate');

// ok: vygl.php.wordpress.ajax-hook-no-auth-audit
add_action('admin_post_recipe_import', 'recipe_ratings_import');

// ok: vygl.php.wordpress.ajax-hook-no-auth-audit
add_action('wp_enqueue_scripts', 'recipe_ratings_assets');

// ok: vygl.php.wordpress.ajax-hook-no-auth-audit
add_filter('wp_ajax_nopriv_recipe_label', 'recipe_ratings_label');

function recipe_ratings_submit(): void
{
    check_ajax_referer('recipe_rate');
    $stars = max(1, min(5, (int) ($_POST['stars'] ?? 0)));
    wp_send_json_success(['stars' => $stars]);
}
