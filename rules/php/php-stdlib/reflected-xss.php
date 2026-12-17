<?php

function greet(): void
{
    $name = $_GET['name'];

    // ruleid: vygl.php.php-stdlib.reflected-xss
    echo "<h1>Hello " . $name . "</h1>";
}

// Set by the web server, not by the client.
function greetServerSetKey(): void
{
    $name = $_SERVER['DOCUMENT_ROOT'];

    // ok: vygl.php.php-stdlib.reflected-xss
    echo "<h1>Hello " . $name . "</h1>";
}

// A request header is client input.
function greetClientHeaderKey(): void
{
    $name = $_SERVER['HTTP_X_ORIGINAL_URL'];

    // ruleid: vygl.php.php-stdlib.reflected-xss
    echo "<h1>Hello " . $name . "</h1>";
}

function show_comment(): void
{
    // ruleid: vygl.php.php-stdlib.reflected-xss
    print($_POST['comment']);
}

function render_search(): void
{
    // ruleid: vygl.php.php-stdlib.reflected-xss
    printf("<p>You searched: %s</p>", $_REQUEST['q']);
}

function reflect_cookie(): void
{
    $theme = $_COOKIE['theme'];

    // ruleid: vygl.php.php-stdlib.reflected-xss
    echo $theme;
}

function reflect_server(): void
{
    $ref = $_SERVER['HTTP_REFERER'];

    // ruleid: vygl.php.php-stdlib.reflected-xss
    echo '<a href="' . $ref . '">back</a>';
}

function reflect_file(): void
{
    $filename = $_FILES['upload']['name'];

    // ruleid: vygl.php.php-stdlib.reflected-xss
    echo "Uploaded: " . $filename;
}

function vprintf_sink(): void
{
    $val = $_GET['v'];

    // ruleid: vygl.php.php-stdlib.reflected-xss
    vprintf("<p>%s</p>", [$val]);
}

function print_r_sink(): void
{
    $data = $_POST['data'];

    // ruleid: vygl.php.php-stdlib.reflected-xss
    print_r($data);
}

function var_dump_sink(): void
{
    $debug = $_GET['debug'];

    // ruleid: vygl.php.php-stdlib.reflected-xss
    var_dump($debug);
}

function die_sink(): void
{
    $msg = $_GET['error'];

    // ruleid: vygl.php.php-stdlib.reflected-xss
    die("<b>Error: " . $msg . "</b>");
}

function exit_sink(): void
{
    $msg = $_REQUEST['msg'];

    // ruleid: vygl.php.php-stdlib.reflected-xss
    exit($msg);
}

function safe_greet(): void
{
    $name = $_GET['name'];

    // ok: vygl.php.php-stdlib.reflected-xss
    echo "<h1>Hello " . htmlspecialchars($name, ENT_QUOTES, 'UTF-8') . "</h1>";
}

function safe_int(): void
{
    $id = $_GET['id'];

    // ok: vygl.php.php-stdlib.reflected-xss
    echo intval($id);
}

function safe_static(): void
{
    // ok: vygl.php.php-stdlib.reflected-xss
    echo "<h1>Welcome back</h1>";
}
