<?php

function download(): void
{
    $file = $_GET['file'];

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
