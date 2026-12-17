<?php

function ping_host(): void
{
    $host = $_GET['host'];

    // ruleid: vygl.php.php-stdlib.command-injection
    system("ping -c 1 " . $host);
}

// Set by the web server, not by the client.
function ping_hostServerSetKey(): void
{
    $host = $_SERVER['DOCUMENT_ROOT'];

    // ok: vygl.php.php-stdlib.command-injection
    system("ping -c 1 " . $host);
}

// A request header is client input.
function ping_hostClientHeaderKey(): void
{
    $host = $_SERVER['HTTP_X_ORIGINAL_URL'];

    // ruleid: vygl.php.php-stdlib.command-injection
    system("ping -c 1 " . $host);
}

function backup(): void
{
    // ruleid: vygl.php.php-stdlib.command-injection
    $out = shell_exec("tar czf /tmp/backup.tgz " . $_POST['dir']);
    echo $out;
}

function resize(): void
{
    // ruleid: vygl.php.php-stdlib.command-injection
    exec("convert " . $_REQUEST['img'] . " -resize 100x100 out.png");
}

function passthru_sink(): void
{
    // ruleid: vygl.php.php-stdlib.command-injection
    passthru("ls " . $_GET['path']);
}

function popen_sink(): void
{
    // ruleid: vygl.php.php-stdlib.command-injection
    $fh = popen("cat " . $_GET['file'], "r");
}

function proc_open_sink(): void
{
    $pipes = [];
    // ruleid: vygl.php.php-stdlib.command-injection
    $ph = proc_open("grep " . $_POST['pattern'] . " /var/log/app.log", [], $pipes);
}

function pcntl_exec_sink(): void
{
    // ruleid: vygl.php.php-stdlib.command-injection
    pcntl_exec($_GET['bin'], ['-c', '1']);
}

function expect_popen_sink(): void
{
    // ruleid: vygl.php.php-stdlib.command-injection
    $stream = expect_popen("ssh " . $_GET['host']);
}

function server_header_sink(): void
{
    $ua = $_SERVER['HTTP_USER_AGENT'];
    // ruleid: vygl.php.php-stdlib.command-injection
    exec("log-ua " . $ua);
}

function safe_escaped(): void
{
    $host = escapeshellarg($_GET['host']);

    // ok: vygl.php.php-stdlib.command-injection
    system("ping -c 1 " . $host);
}

function safe_static(): void
{
    // ok: vygl.php.php-stdlib.command-injection
    system("uptime");
}
