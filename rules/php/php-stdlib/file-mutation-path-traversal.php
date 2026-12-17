<?php

function write_config(): void
{
    $path = $_GET['path'];

    // ruleid: vygl.php.php-stdlib.file-mutation-path-traversal
    file_put_contents('/var/data/' . $path, 'data');
}

// Set by the web server, not by the client.
function write_configServerSetKey(): void
{
    $path = $_SERVER['DOCUMENT_ROOT'];

    // ok: vygl.php.php-stdlib.file-mutation-path-traversal
    file_put_contents('/var/data/' . $path, 'data');
}

// A request header is client input.
function write_configClientHeaderKey(): void
{
    $path = $_SERVER['HTTP_X_ORIGINAL_URL'];

    // ruleid: vygl.php.php-stdlib.file-mutation-path-traversal
    file_put_contents('/var/data/' . $path, 'data');
}

function delete_upload(): void
{
    // ruleid: vygl.php.php-stdlib.file-mutation-path-traversal
    unlink('/var/uploads/' . $_POST['file']);
}

function rename_file(): void
{
    $src = $_REQUEST['src'];
    $dst = $_REQUEST['dst'];

    // ruleid: vygl.php.php-stdlib.file-mutation-path-traversal
    rename('/var/uploads/' . $src, '/var/uploads/' . $dst);
}

function copy_file(): void
{
    $name = $_COOKIE['file'];

    // ruleid: vygl.php.php-stdlib.file-mutation-path-traversal
    copy('/var/uploads/' . $name, '/var/backup/' . $name);
}

function move_upload(): void
{
    $dst = $_POST['dest'];

    // ruleid: vygl.php.php-stdlib.file-mutation-path-traversal
    move_uploaded_file($_FILES['upload']['tmp_name'], '/var/uploads/' . $dst);
}

function create_dir(): void
{
    $dir = $_GET['dir'];

    // ruleid: vygl.php.php-stdlib.file-mutation-path-traversal
    mkdir('/var/data/' . $dir, 0755, true);
}

function remove_dir(): void
{
    // ruleid: vygl.php.php-stdlib.file-mutation-path-traversal
    rmdir('/var/data/' . $_GET['dir']);
}

function set_perms(): void
{
    // ruleid: vygl.php.php-stdlib.file-mutation-path-traversal
    chmod('/var/uploads/' . $_POST['file'], 0644);
}

function create_file(): void
{
    // ruleid: vygl.php.php-stdlib.file-mutation-path-traversal
    touch('/var/logs/' . $_SERVER['HTTP_X_FILENAME']);
}

function create_symlink(): void
{
    $target = $_GET['target'];

    // ruleid: vygl.php.php-stdlib.file-mutation-path-traversal
    symlink($target, '/var/www/links/link');
}

function files_dst(): void
{
    // ruleid: vygl.php.php-stdlib.file-mutation-path-traversal
    file_put_contents('/var/uploads/' . $_FILES['file']['name'], file_get_contents('php://input'));
}

function safe_basename(): void
{
    $name = basename($_POST['file']);

    // ok: vygl.php.php-stdlib.file-mutation-path-traversal
    unlink('/var/uploads/' . $name);
}

function safe_static(): void
{
    // ok: vygl.php.php-stdlib.file-mutation-path-traversal
    file_put_contents('/var/logs/app.log', 'entry');
}

function php_stdlib_file_mutation_path_traversal_realpath_containment(string $base): void
{
    $real = realpath($base . '/' . $_GET['file']);
    if ($real === false || strpos($real, $base . DIRECTORY_SEPARATOR) !== 0) {
        http_response_code(403);
        exit;
    }
    // ok: vygl.php.php-stdlib.file-mutation-path-traversal
    unlink($real);
}

function php_stdlib_file_mutation_path_traversal_realpath_containment_starts_with(string $base): void
{
    $real = realpath($base . '/' . $_GET['file']);
    if (!str_starts_with($real, $base . DIRECTORY_SEPARATOR)) {
        throw new RuntimeException('outside base');
    }
    // ok: vygl.php.php-stdlib.file-mutation-path-traversal
    unlink($real);
}

function php_stdlib_file_mutation_path_traversal_prefix_test_without_realpath(string $base): void
{
    // a prefix test on the raw string does not stop /base/../../etc/passwd
    $path = $base . '/' . $_GET['file'];
    if (strpos($path, $base) !== 0) {
        exit;
    }
    // ruleid: vygl.php.php-stdlib.file-mutation-path-traversal
    unlink($path);
}

function php_stdlib_file_mutation_path_traversal_realpath_without_exit(string $base): void
{
    $real = realpath($base . '/' . $_GET['file']);
    if (strpos($real, $base) !== 0) {
        error_log('outside base');
    }
    // ruleid: vygl.php.php-stdlib.file-mutation-path-traversal
    unlink($real);
}

function php_stdlib_file_mutation_path_traversal_upload_tmp_name(): void
{
    // the server-generated temporary path is not attacker-controlled
    // ok: vygl.php.php-stdlib.file-mutation-path-traversal
    move_uploaded_file($_FILES['doc']['tmp_name'], '/var/app/uploads/fixed.bin');

    $upload = $_FILES['doc'];
    // ok: vygl.php.php-stdlib.file-mutation-path-traversal
    move_uploaded_file($upload['tmp_name'], '/var/app/uploads/fixed.bin');

    // the client-supplied file name is
    // ruleid: vygl.php.php-stdlib.file-mutation-path-traversal
    move_uploaded_file($_FILES['doc']['tmp_name'], '/var/app/uploads/' . $_FILES['doc']['name']);
}

function php_stdlib_file_mutation_path_traversal_tainted_content_fixed_path(): void
{
    // tainted content written to a fixed path is not path traversal
    // ok: vygl.php.php-stdlib.file-mutation-path-traversal
    file_put_contents('reports/latest.txt', $_POST['body']);

    // ruleid: vygl.php.php-stdlib.file-mutation-path-traversal
    file_put_contents('reports/' . $_POST['name'], 'x');
}

function php_stdlib_file_mutation_path_traversal_realpath_containment_inside_and(string $base, bool $isAdmin): void
{
    // the exit is skipped when the other operand is false: not a containment guard
    $real = realpath($base . '/' . $_GET['file']);
    if (strpos($real, $base . DIRECTORY_SEPARATOR) !== 0 && !$isAdmin) {
        exit;
    }
    // ruleid: vygl.php.php-stdlib.file-mutation-path-traversal
    unlink($real);
}

function php_stdlib_file_mutation_path_traversal_realpath_containment_negated(string $base): void
{
    // inverted test: the exit runs for paths INSIDE the base
    $real = realpath($base . '/' . $_GET['file']);
    if (!(strpos($real, $base . DIRECTORY_SEPARATOR) !== 0)) {
        exit;
    }
    // ruleid: vygl.php.php-stdlib.file-mutation-path-traversal
    unlink($real);
}

function php_stdlib_file_mutation_path_traversal_realpath_containment_or_arm(string $base): void
{
    $real = realpath($base . '/' . $_GET['file']);
    if (!$real || strncmp($real, $base . DIRECTORY_SEPARATOR, strlen($base) + 1) !== 0) {
        return;
    }
    // ok: vygl.php.php-stdlib.file-mutation-path-traversal
    unlink($real);
}

function php_stdlib_file_mutation_path_traversal_tmp_name_key_outside_files(): void
{
    // a 'tmp_name' key read from $_POST is ordinary client input, not PHP's upload path
    // ruleid: vygl.php.php-stdlib.file-mutation-path-traversal
    move_uploaded_file($_POST['doc']['tmp_name'], '/var/app/uploads/fixed.bin');

    foreach ($_FILES as $upload) {
        // ok: vygl.php.php-stdlib.file-mutation-path-traversal
        move_uploaded_file($upload['tmp_name'], '/var/app/uploads/fixed.bin');
    }
}
