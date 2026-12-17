<?php

namespace App\Controller;

use Symfony\Bundle\FrameworkBundle\Controller\AbstractController;
use Symfony\Component\HttpFoundation\Request;
use Symfony\Component\HttpFoundation\Session\SessionInterface;

class SessionController extends AbstractController
{
    // ---- $session->set() with $request->query->get() ----
    public function storeQuery(Request $request, SessionInterface $session): void
    {
        // ruleid: vygl.php.trustbound.session-trust-boundary-symfony
        $session->set('role', $request->query->get('role'));
    }

    // ---- $session->set() with $request->request->get() (POST body) ----
    public function storePost(Request $request, SessionInterface $session): void
    {
        $role = $request->request->get('role');
        // ruleid: vygl.php.trustbound.session-trust-boundary-symfony
        $session->set('role', $role);
    }

    // ---- $session->set() with $request->get() (combined query+body) ----
    public function storeCombined(Request $request, SessionInterface $session): void
    {
        // ruleid: vygl.php.trustbound.session-trust-boundary-symfony
        $session->set('username', $request->get('username'));
    }

    // ---- $session->set() with $request->headers->get() ----
    public function storeHeader(Request $request, SessionInterface $session): void
    {
        // ruleid: vygl.php.trustbound.session-trust-boundary-symfony
        $session->set('xff', $request->headers->get('X-Forwarded-For'));
    }

    // ---- $session->set() with $request->cookies->get() ----
    public function storeCookie(Request $request, SessionInterface $session): void
    {
        // ruleid: vygl.php.trustbound.session-trust-boundary-symfony
        $session->set('pref', $request->cookies->get('pref'));
    }

    // ---- $session->replace() with request body array ----
    public function replaceAll(Request $request, SessionInterface $session): void
    {
        $params = $request->request->all();
        // ruleid: vygl.php.trustbound.session-trust-boundary-symfony
        $session->replace($params);
    }

    // ---- $request->getSession()->set() ----
    public function storeViaRequestSession(Request $request): void
    {
        // ruleid: vygl.php.trustbound.session-trust-boundary-symfony
        $request->getSession()->set('is_admin', $request->query->get('is_admin'));
    }

    // ---- PSR-7 getQueryParams() → session ----
    public function storePsr7(\Psr\Http\Message\ServerRequestInterface $psrReq, SessionInterface $session): void
    {
        $params = $psrReq->getQueryParams();
        // ruleid: vygl.php.trustbound.session-trust-boundary-symfony
        $session->set('lang', $params['lang'] ?? null);
    }

    // ---- PSR-7 getParsedBody() → session ----
    public function storePsr7Body(\Psr\Http\Message\ServerRequestInterface $psrReq, SessionInterface $session): void
    {
        $body = $psrReq->getParsedBody();
        // ruleid: vygl.php.trustbound.session-trust-boundary-symfony
        $session->set('token', $body['token'] ?? null);
    }

    // ---- Via $_GET superglobal ----
    public function storeGlobal(SessionInterface $session): void
    {
        // ruleid: vygl.php.trustbound.session-trust-boundary-symfony
        $session->set('lang', $_GET['lang']);
    }

    // ========================================================================
    // OK variants
    // ========================================================================

    // ---- ok: (int) cast ----
    public function safeCast(Request $request, SessionInterface $session): void
    {
        // ok: vygl.php.trustbound.session-trust-boundary-symfony
        $session->set('page', (int)$request->query->get('page'));
    }

    // ---- ok: (int) cast strips string taint ----
    public function safePage(Request $request, SessionInterface $session): void
    {
        // ok: vygl.php.trustbound.session-trust-boundary-symfony
        $session->set('page', (int)$request->query->get('page'));
    }

    // ---- ok: server-derived user id ----
    public function safeUser(SessionInterface $session): void
    {
        $user = $this->getUser();
        // ok: vygl.php.trustbound.session-trust-boundary-symfony
        $session->set('user_id', $user->getId());
    }

    // ---- ok: constant stored ----
    public function safeConstant(SessionInterface $session): void
    {
        // ok: vygl.php.trustbound.session-trust-boundary-symfony
        $session->set('locale', 'en');
    }
}
