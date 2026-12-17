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
