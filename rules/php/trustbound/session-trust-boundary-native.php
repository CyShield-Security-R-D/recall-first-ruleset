<?php

// ========================================================================
// CWE-501 Trust Boundary Violation — native PHP $_SESSION sinks
// ========================================================================

// ---- Basic $_GET → $_SESSION ----
function store_from_get(): void
{
    session_start();
    // ruleid: vygl.php.trustbound.session-trust-boundary-native
    $_SESSION['username'] = $_GET['user'];
}

// Set by the web server, not by the client.
function store_from_getServerSetKey(): void
{
    session_start();
    // ok: vygl.php.trustbound.session-trust-boundary-native
    $_SESSION['username'] = $_SERVER['DOCUMENT_ROOT'];
}

// A request header is client input.
function store_from_getClientHeaderKey(): void
{
    session_start();
    // ruleid: vygl.php.trustbound.session-trust-boundary-native
    $_SESSION['username'] = $_SERVER['HTTP_X_ORIGINAL_URL'];
}

// ---- $_POST → $_SESSION ----
function store_from_post(): void
{
    session_start();
    // ruleid: vygl.php.trustbound.session-trust-boundary-native
    $_SESSION['role'] = $_POST['role'];
}

// ---- $_REQUEST → $_SESSION (privilege key) ----
function store_role_request(): void
{
    session_start();
    // ruleid: vygl.php.trustbound.session-trust-boundary-native
    $_SESSION['is_admin'] = $_REQUEST['is_admin'];
}

// ---- $_COOKIE → $_SESSION ----
function store_from_cookie(): void
{
    session_start();
    // ruleid: vygl.php.trustbound.session-trust-boundary-native
    $_SESSION['pref'] = $_COOKIE['pref'];
}

// ---- $_FILES metadata → $_SESSION ----
function store_filename(): void
{
    session_start();
    // ruleid: vygl.php.trustbound.session-trust-boundary-native
    $_SESSION['last_upload'] = $_FILES['doc']['name'];
}

// ---- $_SERVER HTTP header → $_SESSION ----
function store_referer(): void
{
    session_start();
    // ruleid: vygl.php.trustbound.session-trust-boundary-native
    $_SESSION['return_url'] = $_SERVER['HTTP_REFERER'];
}

// ---- $_SERVER REQUEST_URI → $_SESSION via variable ----
function store_request_uri(): void
{
    session_start();
    $uri = $_SERVER['REQUEST_URI'];
    // ruleid: vygl.php.trustbound.session-trust-boundary-native
    $_SESSION['last_page'] = $uri;
}

// ---- $_SERVER HTTP_USER_AGENT → $_SESSION ----
function store_user_agent(): void
{
    session_start();
    // ruleid: vygl.php.trustbound.session-trust-boundary-native
    $_SESSION['ua'] = $_SERVER['HTTP_USER_AGENT'];
}

// ---- php://input → $_SESSION ----
function store_raw_body(): void
{
    session_start();
    $body = file_get_contents('php://input');
    // ruleid: vygl.php.trustbound.session-trust-boundary-native
    $_SESSION['payload'] = $body;
}

// ---- json_decode(php://input) → $_SESSION ----
function store_json_body(): void
{
    session_start();
    $data = json_decode(file_get_contents('php://input'), true);
    // ruleid: vygl.php.trustbound.session-trust-boundary-native
    $_SESSION['data'] = $data;
}

// ---- Intermediate variable ----
function via_variable(): void
{
    session_start();
    $v = $_GET['token'];
    // ruleid: vygl.php.trustbound.session-trust-boundary-native
    $_SESSION['token'] = $v;
}

// ========================================================================
// OK variants — validated/sanitized before storage
// ========================================================================

// ---- ok: intval cast ----
function safe_int_cast(): void
{
    session_start();
    // ok: vygl.php.trustbound.session-trust-boundary-native
    $_SESSION['page'] = intval($_GET['page']);
}

// ---- ok: (int) cast ----
function safe_int_cast2(): void
{
    session_start();
    // ok: vygl.php.trustbound.session-trust-boundary-native
    $_SESSION['user_id'] = (int)$_POST['user_id'];
}

// ---- ok: filter_var validation ----
function safe_filter(): void
{
    session_start();
    $email = filter_var($_POST['email'], FILTER_VALIDATE_EMAIL);
    // ok: vygl.php.trustbound.session-trust-boundary-native
    $_SESSION['email'] = $email;
}

// ---- ok: server-derived value (not raw client input) ----
function safe_server_derived(): void
{
    session_start();
    $user = get_user_from_db();
    // ok: vygl.php.trustbound.session-trust-boundary-native
    $_SESSION['user_id'] = $user->id;
}

function get_user_from_db(): object
{
    return (object)['id' => 42];
}

