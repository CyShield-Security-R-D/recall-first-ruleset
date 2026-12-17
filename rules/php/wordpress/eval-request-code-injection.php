<?php

function wp_run_snippet(): void
{
    $code = $_POST['php_snippet'];

    // ruleid: vygl.php.wordpress.eval-request-code-injection
    eval($code);
}

function wp_build_callback(): void
{
    $body = $_GET['expr'];

    // ruleid: vygl.php.wordpress.eval-request-code-injection
    $fn = create_function('$x', $body);
}

function wp_assert_check(): void
{
    // ruleid: vygl.php.wordpress.eval-request-code-injection
    assert($_REQUEST['check']);
}

function wp_run_fixed_safe(): void
{
    // ok: vygl.php.wordpress.eval-request-code-injection
    eval('$total = 1 + 2;');
}

function wp_template_safe(): void
{
    $name = sanitize_text_field($_POST['name']);

    // ok: vygl.php.wordpress.eval-request-code-injection
    echo esc_html("Hello, {$name}");
}
