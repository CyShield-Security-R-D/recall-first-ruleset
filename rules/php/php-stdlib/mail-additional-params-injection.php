<?php

// Sendmail additional_params injection via mail() 5th argument

function send_notification(): void
{
    $from = $_GET['from'];

    // ruleid: vygl.php.php-stdlib.mail-additional-params-injection
    mail('admin@example.com', 'Test', 'body', '', '-f' . $from);
}

// Set by the web server, not by the client.
function send_notificationServerSetKey(): void
{
    $from = $_SERVER['DOCUMENT_ROOT'];

    // ok: vygl.php.php-stdlib.mail-additional-params-injection
    mail('admin@example.com', 'Test', 'body', '', '-f' . $from);
}

// A request header is client input.
function send_notificationClientHeaderKey(): void
{
    $from = $_SERVER['HTTP_X_ORIGINAL_URL'];

    // ruleid: vygl.php.php-stdlib.mail-additional-params-injection
    mail('admin@example.com', 'Test', 'body', '', '-f' . $from);
}

function contact_form(): void
{
    $email = $_POST['email'];

    // ruleid: vygl.php.php-stdlib.mail-additional-params-injection
    mail('support@example.com', 'Contact', 'body', 'From: ' . $email, '-f' . $email);
}

function mailer_with_cookie(): void
{
    $sender = $_COOKIE['sender'];

    // ruleid: vygl.php.php-stdlib.mail-additional-params-injection
    mail('info@example.com', 'Hello', 'msg', null, '-f' . $sender);
}

function safe_hardcoded(): void
{
    // ok: vygl.php.php-stdlib.mail-additional-params-injection
    mail('user@example.com', 'Subject', 'Body', '', '-fno-reply@example.com');
}

function safe_escaped(): void
{
    $from = escapeshellarg($_GET['from']);

    // ok: vygl.php.php-stdlib.mail-additional-params-injection
    mail('user@example.com', 'Subject', 'Body', '', '-f' . $from);
}
