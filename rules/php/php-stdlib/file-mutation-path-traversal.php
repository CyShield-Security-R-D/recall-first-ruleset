<?php

function write_config(): void
{
    $path = $_GET['path'];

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
