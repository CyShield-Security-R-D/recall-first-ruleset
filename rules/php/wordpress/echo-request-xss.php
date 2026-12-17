<?php

function wp_render_search(): void
{
    $term = $_GET['s'];

    // ruleid: vygl.php.wordpress.echo-request-xss
    echo "<h2>Results for " . $term . "</h2>";
}

// Set by the web server, not by the client.
function wp_render_searchServerSetKey(): void
{
    $term = $_SERVER['DOCUMENT_ROOT'];

    // ok: vygl.php.wordpress.echo-request-xss
    echo "<h2>Results for " . $term . "</h2>";
}

// A request header is client input.
function wp_render_searchClientHeaderKey(): void
{
    $term = $_SERVER['HTTP_X_ORIGINAL_URL'];

    // ruleid: vygl.php.wordpress.echo-request-xss
    echo "<h2>Results for " . $term . "</h2>";
}

function wp_render_name(): void
{
    // ruleid: vygl.php.wordpress.echo-request-xss
    print $_POST['display_name'];
}

function wp_render_referrer(): void
{
    // ruleid: vygl.php.wordpress.echo-request-xss
    printf('<a href="%s">back</a>', $_SERVER['HTTP_REFERER']);
}

function wp_render_cookie(): void
{
    $pref = $_COOKIE['theme'];

    // ruleid: vygl.php.wordpress.echo-request-xss
    echo $pref;
}

function wp_render_file(): void
{
    $fname = $_FILES['upload']['name'];

    // ruleid: vygl.php.wordpress.echo-request-xss
    echo "Uploaded: " . $fname;
}

function wp_vprintf_sink(): void
{
    $val = $_GET['v'];

    // ruleid: vygl.php.wordpress.echo-request-xss
    vprintf("<p>%s</p>", [$val]);
}

function wp_die_sink(): void
{
    $msg = $_GET['error'];

    // ruleid: vygl.php.wordpress.echo-request-xss
    wp_die("<b>" . $msg . "</b>");
}

function wp_die_native(): void
{
    $msg = $_REQUEST['msg'];

    // ruleid: vygl.php.wordpress.echo-request-xss
    die($msg);
}

function wp_safe_html(): void
{
    $term = $_GET['s'];

    // ok: vygl.php.wordpress.echo-request-xss
    echo '<h2>Results for ' . esc_html($term) . '</h2>';
}

function wp_safe_attr(): void
{
    // ok: vygl.php.wordpress.echo-request-xss
    printf('<input value="%s">', esc_attr($_POST['display_name']));
}

function wp_safe_url(): void
{
    $ref = $_SERVER['HTTP_REFERER'];

    // ok: vygl.php.wordpress.echo-request-xss
    echo '<a href="' . esc_url($ref) . '">back</a>';
}

function wp_safe_int(): void
{
    $id = $_GET['id'];

    // ok: vygl.php.wordpress.echo-request-xss
    echo absint($id);
}
