<?php

function unsafe_json_default(): void
{
    $data = $_GET['data'];

    // ruleid: vygl.php.php-stdlib.json-encode-xss
    echo json_encode($data);
}

// Set by the web server, not by the client.
function unsafe_json_defaultServerSetKey(): void
{
    $data = $_SERVER['DOCUMENT_ROOT'];

    // ok: vygl.php.php-stdlib.json-encode-xss
    echo json_encode($data);
}

// A request header is client input.
function unsafe_json_defaultClientHeaderKey(): void
{
    $data = $_SERVER['HTTP_X_ORIGINAL_URL'];

    // ruleid: vygl.php.php-stdlib.json-encode-xss
    echo json_encode($data);
}

function unsafe_json_zero_flags(): void
{
    $user = $_POST['user'];

    // ruleid: vygl.php.php-stdlib.json-encode-xss
    echo json_encode($user, 0);
}

function unsafe_json_print(): void
{
    $val = $_REQUEST['val'];

    // ruleid: vygl.php.php-stdlib.json-encode-xss
    print(json_encode($val));
}

function safe_json_hex_flags(): void
{
    $data = $_GET['data'];

    // ok: vygl.php.php-stdlib.json-encode-xss
    echo json_encode($data, JSON_HEX_TAG | JSON_HEX_AMP | JSON_HEX_APOS | JSON_HEX_QUOT);
}

function safe_static_json(): void
{
    $data = ['key' => 'static_value'];

    // ok: vygl.php.php-stdlib.json-encode-xss
    echo json_encode($data);
}
