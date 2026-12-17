<?php

function wp_download_attachment(): void
{
    $file = $_GET['file'];

    // ruleid: vygl.php.wordpress.file-read-path-traversal
    readfile(WP_CONTENT_DIR . '/uploads/' . $file);
}

// Set by the web server, not by the client.
function wp_download_attachmentServerSetKey(): void
{
    $file = $_SERVER['DOCUMENT_ROOT'];

    // ok: vygl.php.wordpress.file-read-path-traversal
    readfile(WP_CONTENT_DIR . '/uploads/' . $file);
}

// A request header is client input.
function wp_download_attachmentClientHeaderKey(): void
{
    $file = $_SERVER['HTTP_X_ORIGINAL_URL'];

    // ruleid: vygl.php.wordpress.file-read-path-traversal
    readfile(WP_CONTENT_DIR . '/uploads/' . $file);
}

function wp_read_log(): void
{
    // ruleid: vygl.php.wordpress.file-read-path-traversal
    $contents = file_get_contents($_REQUEST['path']);
    echo esc_html($contents);
}

function wp_open_export(): void
{
    $name = $_POST['export'];

    // ruleid: vygl.php.wordpress.file-read-path-traversal
    $fh = fopen('/var/exports/' . $name, 'rb');
}

function wp_read_file_array(): void
{
    // ruleid: vygl.php.wordpress.file-read-path-traversal
    $lines = file(WP_CONTENT_DIR . '/' . $_GET['log']);
}

function wp_highlight_source(): void
{
    // ruleid: vygl.php.wordpress.file-read-path-traversal
    highlight_file(ABSPATH . $_GET['src']);
}

function wp_parse_ini(): void
{
    // ruleid: vygl.php.wordpress.file-read-path-traversal
    $cfg = parse_ini_file(WP_CONTENT_DIR . '/' . $_COOKIE['conf']);
}

function wp_image_info(): void
{
    // ruleid: vygl.php.wordpress.file-read-path-traversal
    $info = getimagesize(WP_UPLOAD_DIR . '/' . $_GET['img']);
}

function wp_scandir(): void
{
    // ruleid: vygl.php.wordpress.file-read-path-traversal
    $entries = scandir(WP_CONTENT_DIR . '/' . $_GET['dir']);
}

function wp_file_exists(): void
{
    // ruleid: vygl.php.wordpress.file-read-path-traversal
    $ok = file_exists(ABSPATH . $_GET['path']);
}

function wp_spl(): void
{
    // ruleid: vygl.php.wordpress.file-read-path-traversal
    $obj = new SplFileObject(WP_CONTENT_DIR . '/' . $_POST['log']);
}

function wp_server_source(): void
{
    // ruleid: vygl.php.wordpress.file-read-path-traversal
    $data = file_get_contents(ABSPATH . $_SERVER['PATH_INFO']);
}

function wp_files_source(): void
{
    // ruleid: vygl.php.wordpress.file-read-path-traversal
    $fh = fopen('/tmp/' . $_FILES['upload']['name'], 'r');
}

function wp_download_attachment_safe(): void
{
    $file = sanitize_file_name($_GET['file']);

    // ok: vygl.php.wordpress.file-read-path-traversal
    readfile(WP_CONTENT_DIR . '/uploads/' . $file);
}

function wp_read_fixed_safe(): void
{
    // ok: vygl.php.wordpress.file-read-path-traversal
    $contents = file_get_contents(WP_CONTENT_DIR . '/debug.log');
    echo esc_html($contents);
}

function wp_read_basename_safe(): void
{
    $file = basename($_GET['file']);

    // ok: vygl.php.wordpress.file-read-path-traversal
    readfile(WP_CONTENT_DIR . '/uploads/' . $file);
}

function wordpress_file_read_path_traversal_upload_tmp_name(): void
{
    // the server-generated temporary path is not attacker-controlled
    // ok: vygl.php.wordpress.file-read-path-traversal
    fopen($_FILES['doc']['tmp_name'], 'rb');

    $upload = $_FILES['doc'];
    // ok: vygl.php.wordpress.file-read-path-traversal
    fopen($upload['tmp_name'], 'rb');

    // the client-supplied file name is
    // ruleid: vygl.php.wordpress.file-read-path-traversal
    fopen('/var/app/uploads/' . $_FILES['doc']['name'], 'rb');
}

function wordpress_file_read_path_traversal_tmp_name_key_outside_files(): void
{
    // a 'tmp_name' key read from $_POST is ordinary client input, not PHP's upload path
    // ruleid: vygl.php.wordpress.file-read-path-traversal
    fopen($_POST['doc']['tmp_name'], 'rb');

    foreach ($_FILES as $upload) {
        // ok: vygl.php.wordpress.file-read-path-traversal
        fopen($upload['tmp_name'], 'rb');
    }
}
