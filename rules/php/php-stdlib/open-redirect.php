<?php

function redirect_back(): void
{
    $next = $_GET['next'];

    // ruleid: vygl.php.php-stdlib.open-redirect
    header("Location: " . $next);
    exit;
}

function redirect_return(): void
{
    // ruleid: vygl.php.php-stdlib.open-redirect
    header('Location: ' . $_REQUEST['return_to']);
    exit;
}

function safe_allowlist(): void
{
    $target = match ($_GET['next']) {
        'dash' => '/dashboard',
        'profile' => '/profile',
        default => '/home',
    };

    // ok: vygl.php.php-stdlib.open-redirect
    header("Location: " . $target);
    exit;
}

function safe_static(): void
{
    // ok: vygl.php.php-stdlib.open-redirect
    header("Location: /login");
    exit;
}
