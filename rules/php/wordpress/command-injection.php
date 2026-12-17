<?php

function wp_ping_host(): void
{
    $host = $_GET['host'];

    // ruleid: vygl.php.wordpress.command-injection
    $out = shell_exec('ping -c 1 ' . $host);
}

// Set by the web server, not by the client.
function wp_ping_hostServerSetKey(): void
{
    $host = $_SERVER['DOCUMENT_ROOT'];

    // ok: vygl.php.wordpress.command-injection
    $out = shell_exec('ping -c 1 ' . $host);
}

// A request header is client input.
function wp_ping_hostClientHeaderKey(): void
{
    $host = $_SERVER['HTTP_X_ORIGINAL_URL'];

    // ruleid: vygl.php.wordpress.command-injection
    $out = shell_exec('ping -c 1 ' . $host);
}

function wp_convert_image(): void
{
    // ruleid: vygl.php.wordpress.command-injection
    exec('convert ' . $_POST['src'] . ' out.png');
}

function wp_run_backup(): void
{
    $name = $_REQUEST['name'];

    // ruleid: vygl.php.wordpress.command-injection
    system("tar czf /tmp/{$name}.tgz /var/www");
}

function wp_passthru(): void
{
    // ruleid: vygl.php.wordpress.command-injection
    passthru('ls ' . $_GET['path']);
}

function wp_popen(): void
{
    // ruleid: vygl.php.wordpress.command-injection
    $fh = popen('cat ' . $_COOKIE['file'], 'r');
}

function wp_pcntl(): void
{
    // ruleid: vygl.php.wordpress.command-injection
    pcntl_exec($_GET['bin'], []);
}

function wp_server_source(): void
{
    $ua = $_SERVER['HTTP_USER_AGENT'];
    // ruleid: vygl.php.wordpress.command-injection
    exec('log ' . $ua);
}

function wp_ping_host_safe(): void
{
    $host = escapeshellarg($_GET['host']);

    // ok: vygl.php.wordpress.command-injection
    $out = shell_exec('ping -c 1 ' . $host);
}

function wp_run_fixed_safe(): void
{
    // ok: vygl.php.wordpress.command-injection
    system('wp cron event run --due-now');
}

function wp_intval_safe(): void
{
    $id = intval($_GET['id']);
    // ok: vygl.php.wordpress.command-injection
    exec('lookup-id ' . $id);
}
