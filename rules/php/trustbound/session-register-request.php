<?php

// CWE-501: legacy session_register() always flagged (trust-boundary concern)

function legacy_register_role(): void
{
    session_start();
    $role = $_POST['role'];
    // ruleid: vygl.php.trustbound.session-register-request
    session_register('role');
}

function legacy_register_user(): void
{
    session_start();
    $username = $_GET['username'];
    // ruleid: vygl.php.trustbound.session-register-request
    session_register('username');
}

// ---- no ok variant: session_register() is always flagged as legacy/risky ----
