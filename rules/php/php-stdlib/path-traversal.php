<?php

function download(): void
{
    $file = $_GET['file'];

    // ruleid: vygl.php.php-stdlib.path-traversal
    readfile('/var/www/uploads/' . $file);
}

// Set by the web server, not by the client.
function downloadServerSetKey(): void
{
    $file = $_SERVER['DOCUMENT_ROOT'];

    // ok: vygl.php.php-stdlib.path-traversal
    readfile('/var/www/uploads/' . $file);
}

// A request header is client input.
function downloadClientHeaderKey(): void
{
    $file = $_SERVER['HTTP_X_ORIGINAL_URL'];

    // ruleid: vygl.php.php-stdlib.path-traversal
    readfile('/var/www/uploads/' . $file);
}

function read_doc(): void
{
    // ruleid: vygl.php.php-stdlib.path-traversal
    $data = file_get_contents('/data/' . $_REQUEST['doc']);
    echo strlen($data);
}

function open_log(): void
{
    // ruleid: vygl.php.php-stdlib.path-traversal
    $fh = fopen($_POST['path'], 'r');
    fclose($fh);
}

function read_file_array(): void
{
    // ruleid: vygl.php.php-stdlib.path-traversal
    $lines = file('/var/data/' . $_GET['name']);
}

function highlight_source(): void
{
    // ruleid: vygl.php.php-stdlib.path-traversal
    highlight_file('/app/' . $_GET['src']);
}

function parse_ini(): void
{
    // ruleid: vygl.php.php-stdlib.path-traversal
    $cfg = parse_ini_file('/etc/' . $_COOKIE['conf']);
}

function load_xml(): void
{
    // ruleid: vygl.php.php-stdlib.path-traversal
    $xml = simplexml_load_file('/data/' . $_GET['feed']);
}

function image_size(): void
{
    // ruleid: vygl.php.php-stdlib.path-traversal
    $info = getimagesize('/uploads/' . $_POST['img']);
}

function open_zip(): void
{
    $zip = new ZipArchive();
    // ruleid: vygl.php.php-stdlib.path-traversal
    $zip->open($_GET['archive']);
}

function list_dir(): void
{
    // ruleid: vygl.php.php-stdlib.path-traversal
    $files = scandir('/var/data/' . $_GET['dir']);
}

function glob_files(): void
{
    // ruleid: vygl.php.php-stdlib.path-traversal
    $matches = glob('/uploads/' . $_GET['pattern'] . '*.txt');
}

function check_existence(): void
{
    // ruleid: vygl.php.php-stdlib.path-traversal
    $exists = file_exists('/var/data/' . $_SERVER['PATH_INFO']);
}

function spl_read(): void
{
    // ruleid: vygl.php.php-stdlib.path-traversal
    $obj = new SplFileObject('/var/logs/' . $_GET['log']);
}

function server_source(): void
{
    // ruleid: vygl.php.php-stdlib.path-traversal
    $data = file_get_contents('/var/data/' . $_SERVER['REQUEST_URI']);
}

function files_source(): void
{
    // ruleid: vygl.php.php-stdlib.path-traversal
    $fh = fopen('/var/store/' . $_FILES['upload']['name'], 'rb');
}

function safe_basename(): void
{
    $name = basename($_GET['file']);

    // ok: vygl.php.php-stdlib.path-traversal
    readfile('/var/www/uploads/' . $name);
}

function safe_static(): void
{
    // ok: vygl.php.php-stdlib.path-traversal
    $data = file_get_contents('/etc/app/config.json');
    echo strlen($data);
}

function php_stdlib_path_traversal_realpath_containment(string $base): void
{
    $real = realpath($base . '/' . $_GET['file']);
    if ($real === false || strpos($real, $base . DIRECTORY_SEPARATOR) !== 0) {
        http_response_code(403);
        exit;
    }
    // ok: vygl.php.php-stdlib.path-traversal
    readfile($real);
}

function php_stdlib_path_traversal_realpath_containment_starts_with(string $base): void
{
    $real = realpath($base . '/' . $_GET['file']);
    if (!str_starts_with($real, $base . DIRECTORY_SEPARATOR)) {
        throw new RuntimeException('outside base');
    }
    // ok: vygl.php.php-stdlib.path-traversal
    readfile($real);
}

function php_stdlib_path_traversal_prefix_test_without_realpath(string $base): void
{
    // a prefix test on the raw string does not stop /base/../../etc/passwd
    $path = $base . '/' . $_GET['file'];
    if (strpos($path, $base) !== 0) {
        exit;
    }
    // ruleid: vygl.php.php-stdlib.path-traversal
    readfile($path);
}

function php_stdlib_path_traversal_realpath_without_exit(string $base): void
{
    $real = realpath($base . '/' . $_GET['file']);
    if (strpos($real, $base) !== 0) {
        error_log('outside base');
    }
    // ruleid: vygl.php.php-stdlib.path-traversal
    readfile($real);
}

function php_stdlib_path_traversal_upload_tmp_name(): void
{
    // the server-generated temporary path is not attacker-controlled
    // ok: vygl.php.php-stdlib.path-traversal
    fopen($_FILES['doc']['tmp_name'], 'rb');

    $upload = $_FILES['doc'];
    // ok: vygl.php.php-stdlib.path-traversal
    fopen($upload['tmp_name'], 'rb');

    // the client-supplied file name is
    // ruleid: vygl.php.php-stdlib.path-traversal
    fopen('/var/app/uploads/' . $_FILES['doc']['name'], 'rb');
}

function php_stdlib_path_traversal_image_from_bytes(): void
{
    // imagecreatefromstring() takes image bytes, not a path
    // ok: vygl.php.php-stdlib.path-traversal
    $img = imagecreatefromstring(base64_decode($_POST['image']));
}

function php_stdlib_path_traversal_realpath_containment_inside_and(string $base, bool $isAdmin): void
{
    // the exit is skipped when the other operand is false: not a containment guard
    $real = realpath($base . '/' . $_GET['file']);
    if (strpos($real, $base . DIRECTORY_SEPARATOR) !== 0 && !$isAdmin) {
        exit;
    }
    // ruleid: vygl.php.php-stdlib.path-traversal
    readfile($real);
}

function php_stdlib_path_traversal_realpath_containment_negated(string $base): void
{
    // inverted test: the exit runs for paths INSIDE the base
    $real = realpath($base . '/' . $_GET['file']);
    if (!(strpos($real, $base . DIRECTORY_SEPARATOR) !== 0)) {
        exit;
    }
    // ruleid: vygl.php.php-stdlib.path-traversal
    readfile($real);
}

function php_stdlib_path_traversal_realpath_containment_or_arm(string $base): void
{
    $real = realpath($base . '/' . $_GET['file']);
    if (!$real || strncmp($real, $base . DIRECTORY_SEPARATOR, strlen($base) + 1) !== 0) {
        return;
    }
    // ok: vygl.php.php-stdlib.path-traversal
    readfile($real);
}

function php_stdlib_path_traversal_tmp_name_key_outside_files(): void
{
    // a 'tmp_name' key read from $_POST is ordinary client input, not PHP's upload path
    // ruleid: vygl.php.php-stdlib.path-traversal
    fopen($_POST['doc']['tmp_name'], 'rb');

    foreach ($_FILES as $upload) {
        // ok: vygl.php.php-stdlib.path-traversal
        fopen($upload['tmp_name'], 'rb');
    }
}
