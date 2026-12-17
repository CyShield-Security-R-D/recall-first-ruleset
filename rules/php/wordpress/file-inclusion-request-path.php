<?php

function wp_load_template(): void
{
    $tpl = $_GET['template'];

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
