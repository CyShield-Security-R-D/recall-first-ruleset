<?php

function wp_save_export(): void
{
    $path = $_POST['path'];

    // ruleid: vygl.php.wordpress.file-mutation-path-traversal
    file_put_contents(WP_CONTENT_DIR . '/exports/' . $path, 'data');
}

function wp_delete_file(): void
{
    $file = $_GET['file'];

    // ruleid: vygl.php.wordpress.file-mutation-path-traversal
    unlink(WP_CONTENT_DIR . '/uploads/' . $file);
}

function wp_rename_file(): void
{
    $src = $_POST['src'];
    $dst = $_POST['dst'];

    // ruleid: vygl.php.wordpress.file-mutation-path-traversal
    rename(WP_CONTENT_DIR . '/uploads/' . $src, WP_CONTENT_DIR . '/uploads/' . $dst);
}

function wp_copy_file(): void
{
    $name = $_REQUEST['file'];

    // ruleid: vygl.php.wordpress.file-mutation-path-traversal
    copy(WP_CONTENT_DIR . '/uploads/' . $name, WP_CONTENT_DIR . '/backup/' . $name);
}

function wp_move_upload(): void
{
    $dest = $_POST['dest'];

    // ruleid: vygl.php.wordpress.file-mutation-path-traversal
    move_uploaded_file($_FILES['upload']['tmp_name'], WP_CONTENT_DIR . '/uploads/' . $dest);
}

function wp_create_dir(): void
{
    $dir = $_GET['dir'];

    // ruleid: vygl.php.wordpress.file-mutation-path-traversal
    mkdir(WP_CONTENT_DIR . '/' . $dir, 0755, true);
}

function wp_chmod(): void
{
    $file = $_POST['file'];

    // ruleid: vygl.php.wordpress.file-mutation-path-traversal
    chmod(WP_CONTENT_DIR . '/uploads/' . $file, 0644);
}

function wp_touch(): void
{
    // ruleid: vygl.php.wordpress.file-mutation-path-traversal
    touch(WP_CONTENT_DIR . '/' . $_GET['file']);
}

function wp_symlink(): void
{
    $target = $_GET['target'];

    // ruleid: vygl.php.wordpress.file-mutation-path-traversal
    symlink($target, WP_CONTENT_DIR . '/link');
}

function wp_server_source(): void
{
    // ruleid: vygl.php.wordpress.file-mutation-path-traversal
    file_put_contents(WP_CONTENT_DIR . $_SERVER['PATH_INFO'], 'data');
}

function wp_cookie_source(): void
{
    $dest = $_COOKIE['dest'];

    // ruleid: vygl.php.wordpress.file-mutation-path-traversal
    rename('/tmp/tmp_file', WP_CONTENT_DIR . '/' . $dest);
}

function wp_fs_write(): void
{
    global $wp_filesystem;
    $path = $_POST['file'];

    // ruleid: vygl.php.wordpress.file-mutation-path-traversal
    $wp_filesystem->put_contents(WP_CONTENT_DIR . '/' . $path, 'data', FS_CHMOD_FILE);
}

function wp_fs_delete(): void
{
    global $wp_filesystem;

    // ruleid: vygl.php.wordpress.file-mutation-path-traversal
    $wp_filesystem->delete(WP_CONTENT_DIR . '/' . $_GET['file']);
}

function wp_save_safe(): void
{
    $name = sanitize_file_name($_POST['file']);

    // ok: vygl.php.wordpress.file-mutation-path-traversal
    file_put_contents(WP_CONTENT_DIR . '/exports/' . $name, 'data');
}

function wp_delete_safe(): void
{
    $name = basename($_GET['file']);

    // ok: vygl.php.wordpress.file-mutation-path-traversal
    unlink(WP_CONTENT_DIR . '/uploads/' . $name);
}

function wp_static_safe(): void
{
    // ok: vygl.php.wordpress.file-mutation-path-traversal
    file_put_contents(WP_CONTENT_DIR . '/cache/data.json', 'cache');
}
