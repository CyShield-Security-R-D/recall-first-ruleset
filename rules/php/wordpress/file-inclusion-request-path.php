<?php

function wp_load_template(): void
{
    $tpl = $_GET['template'];

    // ruleid: vygl.php.wordpress.file-inclusion-request-path
    include get_template_directory() . '/views/' . $tpl . '.php';
}

// Set by the web server, not by the client.
function wp_load_templateServerSetKey(): void
{
    $tpl = $_SERVER['DOCUMENT_ROOT'];

    // ok: vygl.php.wordpress.file-inclusion-request-path
    include get_template_directory() . '/views/' . $tpl . '.php';
}

// A request header is client input.
function wp_load_templateClientHeaderKey(): void
{
    $tpl = $_SERVER['HTTP_X_ORIGINAL_URL'];

    // ruleid: vygl.php.wordpress.file-inclusion-request-path
    include get_template_directory() . '/views/' . $tpl . '.php';
}

function wp_load_module(): void
{
    // ruleid: vygl.php.wordpress.file-inclusion-request-path
    require_once $_REQUEST['module'];
}

function wp_load_tab(): void
{
    $tab = $_POST['tab'];

    // ruleid: vygl.php.wordpress.file-inclusion-request-path
    include_once plugin_dir_path(__FILE__) . "tabs/{$tab}.php";
}

function wp_load_uploaded_module(): void
{
    // ruleid: vygl.php.wordpress.file-inclusion-request-path
    include plugin_dir_path(__FILE__) . $_FILES['module']['name'];
}

function wp_load_template_safe(): void
{
    $tpl = basename($_GET['template']);

    // ok: vygl.php.wordpress.file-inclusion-request-path
    include get_template_directory() . '/views/' . $tpl . '.php';
}

function wp_load_allowlisted(): void
{
    $file = 'general.php';
    if ($_GET['tab'] === 'advanced') {
        $file = 'advanced.php';
    }

    // ok: vygl.php.wordpress.file-inclusion-request-path
    include __DIR__ . '/tabs/' . $file;
}
