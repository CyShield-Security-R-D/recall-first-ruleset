<?php

function unsafe_json_default(): void
{
    $data = $_GET['data'];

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
