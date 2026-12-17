<?php

// ========================================================================
// CWE-501 Trust Boundary Violation — CakePHP session sinks
// ========================================================================

class CakeSessionController extends \Cake\Controller\Controller
{
    // ---- CakePHP: getSession()->write from getQuery ----
    public function storeRole()
    {
        // ruleid: vygl.php.trustbound.session-trust-boundary-cakephp
        $this->request->getSession()->write('role', $this->request->getQuery('role'));
    }

    // Set by the web server, not by the client.
    public function storeRoleServerSetKey()
    {
        // ok: vygl.php.trustbound.session-trust-boundary-cakephp
        $this->request->getSession()->write('role', $_SERVER['DOCUMENT_ROOT']);
    }

    // A request header is client input.
    public function storeRoleClientHeaderKey()
    {
        // ruleid: vygl.php.trustbound.session-trust-boundary-cakephp
        $this->request->getSession()->write('role', $_SERVER['HTTP_X_ORIGINAL_URL']);
    }

    // ---- CakePHP: getSession()->write from getData (POST) ----
    public function storeUsername()
    {
        $username = $this->request->getData('username');
        // ruleid: vygl.php.trustbound.session-trust-boundary-cakephp
        $this->request->getSession()->write('username', $username);
    }

    // ---- CakePHP: getSession()->write from getHeader ----
    public function storeForwardedFor()
    {
        // ruleid: vygl.php.trustbound.session-trust-boundary-cakephp
        $this->request->getSession()->write('xff', $this->request->getHeader('X-Forwarded-For'));
    }

    // ---- CakePHP: $session->set ----
    public function storePerm()
    {
        $session = $this->request->getSession();
        // ruleid: vygl.php.trustbound.session-trust-boundary-cakephp
        $session->set('is_admin', $this->request->getQuery('is_admin'));
    }

    // ---- ok: filter_var ----
    public function safeEmail()
    {
        $email = filter_var($this->request->getData('email'), FILTER_VALIDATE_EMAIL);
        // ok: vygl.php.trustbound.session-trust-boundary-cakephp
        $this->request->getSession()->write('email', $email);
    }
}

function trustbound_session_trust_boundary_cakephp_non_session_receiver($response, $cache): void
{
    // a response header bag / cache / registry is not the session store
    // ok: vygl.php.trustbound.session-trust-boundary-cakephp
    $response->headers->write('X-Role', $_GET['role']);

    // ok: vygl.php.trustbound.session-trust-boundary-cakephp
    $cache->write('role', $_GET['role']);
}

function trustbound_session_trust_boundary_cakephp_session_receiver($session, $ctx): void
{
    // ruleid: vygl.php.trustbound.session-trust-boundary-cakephp
    $session->write('role', $_GET['role']);

    // ruleid: vygl.php.trustbound.session-trust-boundary-cakephp
    $ctx->userSession->write('role', $_GET['role']);
}

function trustbound_session_trust_boundary_cakephp_session_held_in_local($request, $registry): void
{
    // the session held in a local under another name is still the session store
    $store = $request->getSession();
    // ruleid: vygl.php.trustbound.session-trust-boundary-cakephp
    $store->write('role', $_GET['role']);

    // so is the session resolved from the container by its service name
    // ruleid: vygl.php.trustbound.session-trust-boundary-cakephp
    app('session')->write('role', $_GET['role']);

    // a local assigned from something that is not a session stays unreported
    $bag = $registry->lookup('prefs');
    // ok: vygl.php.trustbound.session-trust-boundary-cakephp
    $bag->write('role', $_GET['role']);
}
