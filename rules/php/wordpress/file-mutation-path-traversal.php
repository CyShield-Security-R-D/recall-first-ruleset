<?php

function wp_save_export(): void
{
    $path = $_POST['path'];

    // ruleid: vygl.php.wordpress.file-mutation-path-traversal
    file_put_contents(WP_CONTENT_DIR . '/exports/' . $path, 'data');
}

// Set by the web server, not by the client.
function wp_save_exportServerSetKey(): void
{
    $path = $_SERVER['DOCUMENT_ROOT'];

    // ok: vygl.php.wordpress.file-mutation-path-traversal
    file_put_contents(WP_CONTENT_DIR . '/exports/' . $path, 'data');
}

// A request header is client input.
function wp_save_exportClientHeaderKey(): void
{
    $path = $_SERVER['HTTP_X_ORIGINAL_URL'];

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

function wordpress_file_mutation_path_traversal_upload_tmp_name(): void
{
    // the server-generated temporary path is not attacker-controlled
    // ok: vygl.php.wordpress.file-mutation-path-traversal
    move_uploaded_file($_FILES['doc']['tmp_name'], '/var/app/uploads/fixed.bin');

    $upload = $_FILES['doc'];
    // ok: vygl.php.wordpress.file-mutation-path-traversal
    move_uploaded_file($upload['tmp_name'], '/var/app/uploads/fixed.bin');

    // the client-supplied file name is
    // ruleid: vygl.php.wordpress.file-mutation-path-traversal
    move_uploaded_file($_FILES['doc']['tmp_name'], '/var/app/uploads/' . $_FILES['doc']['name']);
}

function wordpress_file_mutation_path_traversal_tainted_content_fixed_path(): void
{
    // tainted content written to a fixed path is not path traversal
    // ok: vygl.php.wordpress.file-mutation-path-traversal
    file_put_contents('reports/latest.txt', $_POST['body']);

    // ruleid: vygl.php.wordpress.file-mutation-path-traversal
    file_put_contents('reports/' . $_POST['name'], 'x');
}

function wordpress_file_mutation_path_traversal_tmp_name_key_outside_files(): void
{
    // a 'tmp_name' key read from $_POST is ordinary client input, not PHP's upload path
    // ruleid: vygl.php.wordpress.file-mutation-path-traversal
    move_uploaded_file($_POST['doc']['tmp_name'], '/var/app/uploads/fixed.bin');

    foreach ($_FILES as $upload) {
        // ok: vygl.php.wordpress.file-mutation-path-traversal
        move_uploaded_file($upload['tmp_name'], '/var/app/uploads/fixed.bin');
    }
}
