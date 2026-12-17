<?php

function handle_form(): void
{
    // ruleid: vygl.php.php-stdlib.extract-request
    extract($_POST);

    echo $name ?? '';
}

function handle_query(): void
{
    // ruleid: vygl.php.php-stdlib.extract-request
    extract($_GET, EXTR_OVERWRITE);

    echo $page ?? '';
}

function safe_named(): void
{
    // ok: vygl.php.php-stdlib.extract-request
    $name = $_POST['name'] ?? '';

    echo $name;
}

function safe_local_array(): void
{
    $defaults = ['page' => 1, 'limit' => 20];

    // ok: vygl.php.php-stdlib.extract-request
    extract($defaults);

    echo $page;
}
