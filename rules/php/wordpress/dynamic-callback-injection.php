<?php

function wp_dispatch_action(): void
{
    $cb = $_GET['callback'];

    // ruleid: vygl.php.wordpress.dynamic-callback-injection
    call_user_func($cb, 'arg');
}

function wp_dispatch_args(): void
{
    $fn = $_POST['fn'];

    // ruleid: vygl.php.wordpress.dynamic-callback-injection
    call_user_func_array($fn, $_POST['args']);
}

function wp_dynamic_call(): void
{
    $handler = $_REQUEST['handler'];

    // ruleid: vygl.php.wordpress.dynamic-callback-injection
    $handler();
}

function wp_dispatch_allowlisted(): void
{
    $cb = 'mysite_refresh';
    if ($_GET['action'] === 'clear') {
        $cb = 'mysite_clear';
    }

    // ok: vygl.php.wordpress.dynamic-callback-injection
    call_user_func($cb);
}
