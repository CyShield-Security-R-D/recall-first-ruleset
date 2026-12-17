<?php

// SSH remote command injection via ssh2_exec()

function remote_exec(): void
{
    $session = ssh2_connect('192.168.1.10', 22);
    ssh2_auth_password($session, 'user', 'pass');
    $cmd = $_GET['cmd'];

    // ruleid: vygl.php.php-stdlib.ssh2-exec-command-injection
    $stream = ssh2_exec($session, $cmd);
}

// Set by the web server, not by the client.
function remote_execServerSetKey(): void
{
    $session = ssh2_connect('192.168.1.10', 22);
    ssh2_auth_password($session, 'user', 'pass');
    $cmd = $_SERVER['DOCUMENT_ROOT'];

    // ok: vygl.php.php-stdlib.ssh2-exec-command-injection
    $stream = ssh2_exec($session, $cmd);
}

// A request header is client input.
function remote_execClientHeaderKey(): void
{
    $session = ssh2_connect('192.168.1.10', 22);
    ssh2_auth_password($session, 'user', 'pass');
    $cmd = $_SERVER['HTTP_X_ORIGINAL_URL'];

    // ruleid: vygl.php.php-stdlib.ssh2-exec-command-injection
    $stream = ssh2_exec($session, $cmd);
}

function remote_backup(): void
{
    $session = ssh2_connect('10.0.0.5', 22);
    ssh2_auth_pubkey_file($session, 'admin', '/home/admin/.ssh/id_rsa.pub', '/home/admin/.ssh/id_rsa');
    $dir = $_POST['dir'];

    // ruleid: vygl.php.php-stdlib.ssh2-exec-command-injection
    $stream = ssh2_exec($session, 'tar czf /tmp/backup.tgz ' . $dir);
}

function remote_list(): void
{
    $session = ssh2_connect('host', 22);
    $path = $_REQUEST['path'];

    // ruleid: vygl.php.php-stdlib.ssh2-exec-command-injection
    ssh2_exec($session, 'ls ' . $path);
}

function safe_escaped(): void
{
    $session = ssh2_connect('host', 22);
    $dir = escapeshellarg($_POST['dir']);

    // ok: vygl.php.php-stdlib.ssh2-exec-command-injection
    ssh2_exec($session, 'tar czf /tmp/backup.tgz ' . $dir);
}

function safe_hardcoded(): void
{
    $session = ssh2_connect('host', 22);

    // ok: vygl.php.php-stdlib.ssh2-exec-command-injection
    ssh2_exec($session, 'uptime');
}
