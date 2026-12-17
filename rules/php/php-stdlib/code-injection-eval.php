<?php

function run_expr(): void
{
    $expr = $_GET['expr'];

    // ruleid: vygl.php.php-stdlib.code-injection-eval
    eval('$result = ' . $expr . ';');
}

function dynamic_assert(): void
{
    // ruleid: vygl.php.php-stdlib.code-injection-eval
    assert($_REQUEST['check']);
}

function build_callback(): void
{
    // ruleid: vygl.php.php-stdlib.code-injection-eval
    $fn = create_function('$x', 'return ' . $_POST['body'] . ';');
    $fn(1);
}

function safe_switch(): void
{
    $op = $_GET['op'];

    // ok: vygl.php.php-stdlib.code-injection-eval
    $result = match ($op) {
        'inc' => 1 + 1,
        'dec' => 1 - 1,
        default => 0,
    };
    echo $result;
}
