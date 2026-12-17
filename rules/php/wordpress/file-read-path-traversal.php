<?php

function wp_download_attachment(): void
{
    $file = $_GET['file'];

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
