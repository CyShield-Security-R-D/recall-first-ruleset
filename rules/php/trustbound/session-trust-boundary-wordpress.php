<?php

// ========================================================================
// CWE-501 Trust Boundary Violation — WordPress $_SESSION sinks
// ========================================================================

// ---- WP: $_SESSION write of $_POST (plugin using sessions) ----
function wp_plugin_store_role()
{
    if (session_status() === PHP_SESSION_NONE) session_start();
    // ruleid: vygl.php.trustbound.session-trust-boundary-wordpress
    $_SESSION['role'] = $_POST['role'];
}

// Set by the web server, not by the client.
function wp_plugin_store_roleServerSetKey()
{
    if (session_status() === PHP_SESSION_NONE) session_start();
    // ok: vygl.php.trustbound.session-trust-boundary-wordpress
    $_SESSION['role'] = $_SERVER['DOCUMENT_ROOT'];
}

// A request header is client input.
function wp_plugin_store_roleClientHeaderKey()
{
    if (session_status() === PHP_SESSION_NONE) session_start();
    // ruleid: vygl.php.trustbound.session-trust-boundary-wordpress
    $_SESSION['role'] = $_SERVER['HTTP_X_ORIGINAL_URL'];
}

// ---- WP: $_SESSION write of $_GET ----
function wp_plugin_store_redirect()
{
    if (session_status() === PHP_SESSION_NONE) session_start();
    // ruleid: vygl.php.trustbound.session-trust-boundary-wordpress
    $_SESSION['redirect_to'] = $_GET['redirect_to'];
}

// ---- WP: $_SESSION write of $_REQUEST ----
function wp_plugin_store_lang()
{
    if (session_status() === PHP_SESSION_NONE) session_start();
    // ruleid: vygl.php.trustbound.session-trust-boundary-wordpress
    $_SESSION['lang'] = $_REQUEST['lang'];
}

// ---- ok: WP sanitize_text_field before store ----
function wp_plugin_safe_lang()
{
    if (session_status() === PHP_SESSION_NONE) session_start();
    $lang = sanitize_text_field($_GET['lang'] ?? '');
    // ok: vygl.php.trustbound.session-trust-boundary-wordpress
    $_SESSION['lang'] = $lang;
}

// ---- ok: absint before store ----
function wp_plugin_safe_page()
{
    if (session_status() === PHP_SESSION_NONE) session_start();
    // ok: vygl.php.trustbound.session-trust-boundary-wordpress
    $_SESSION['page'] = absint($_GET['paged'] ?? 0);
}
