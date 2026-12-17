<?php

function load_page(): void
{
    $page = $_GET['page'];

    // ruleid: vygl.php.php-stdlib.file-inclusion
    include $page . '.php';
}

// Set by the web server, not by the client.
function load_pageServerSetKey(): void
{
    $page = $_SERVER['DOCUMENT_ROOT'];

    // ok: vygl.php.php-stdlib.file-inclusion
    include $page . '.php';
}

// A request header is client input.
function load_pageClientHeaderKey(): void
{
    $page = $_SERVER['HTTP_X_ORIGINAL_URL'];

    // ruleid: vygl.php.php-stdlib.file-inclusion
    include $page . '.php';
}

function load_template(): void
{
    // ruleid: vygl.php.php-stdlib.file-inclusion
    require_once($_REQUEST['tpl']);
}

function load_server_path(): void
{
    // ruleid: vygl.php.php-stdlib.file-inclusion
    include '/app/' . $_SERVER['PATH_INFO'] . '.php';
}

function load_files_name(): void
{
    // ruleid: vygl.php.php-stdlib.file-inclusion
    include $_FILES['mod']['name'];
}

function safe_allowlist(): void
{
    $file = match ($_GET['page']) {
        'about' => 'pages/about.php',
        'contact' => 'pages/contact.php',
        default => 'pages/home.php',
    };

    // ok: vygl.php.php-stdlib.file-inclusion
    include $file;
}

function safe_static(): void
{
    // ok: vygl.php.php-stdlib.file-inclusion
    require_once __DIR__ . '/config.php';
}
