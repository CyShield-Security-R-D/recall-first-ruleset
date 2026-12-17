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

    // A parameter declared with a request type is request data under any name.
    public function storeQueryTypedOtherName(Request $incoming, SessionInterface $session): void
    {
        // ruleid: vygl.php.trustbound.session-trust-boundary-symfony
        $session->set('role', $incoming->query->get('role'));
    }

    // A registry / container / cache accessor is not request data.
    public function storeQueryNonRequestReceiver(Request $request, SessionInterface $session): void
    {
        // ok: vygl.php.trustbound.session-trust-boundary-symfony
        $session->set('role', $this->registry->query->get('role'));
    }

    // A request object held in a local under another name is still request data.
    public function storeQueryRequestHeldInLocal(Request $request, SessionInterface $session): void
    {
        $held = $this->requestStack->getCurrentRequest();

        // ruleid: vygl.php.trustbound.session-trust-boundary-symfony
        $session->set('role', $held->query->get('role'));
    }

    // So is the request resolved from the container by its service name.
    public function storeQueryRequestFromContainer(Request $request, SessionInterface $session): void
    {
        // ruleid: vygl.php.trustbound.session-trust-boundary-symfony
        $session->set('role', app('request')->query->get('role'));
    }

    // A local assigned from something that is not a request stays untracked.
    public function storeQueryRegistryHeldInLocal(Request $request, SessionInterface $session): void
    {
        $held = $this->registry;

        // ok: vygl.php.trustbound.session-trust-boundary-symfony
        $session->set('role', $held->query->get('role'));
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

    // Set by the web server, not by the client.
    public function storeGlobalServerSetKey(SessionInterface $session): void
    {
        // ok: vygl.php.trustbound.session-trust-boundary-symfony
        $session->set('lang', $_SERVER['DOCUMENT_ROOT']);
    }

    // A request header is client input.
    public function storeGlobalClientHeaderKey(SessionInterface $session): void
    {
        // ruleid: vygl.php.trustbound.session-trust-boundary-symfony
        $session->set('lang', $_SERVER['HTTP_X_ORIGINAL_URL']);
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

function trustbound_session_trust_boundary_symfony_non_session_receiver($response, $cache): void
{
    // a response header bag / cache / registry is not the session store
    // ok: vygl.php.trustbound.session-trust-boundary-symfony
    $response->headers->set('X-Role', $_GET['role']);

    // ok: vygl.php.trustbound.session-trust-boundary-symfony
    $cache->set('role', $_GET['role']);
}

function trustbound_session_trust_boundary_symfony_session_receiver($session, $ctx): void
{
    // ruleid: vygl.php.trustbound.session-trust-boundary-symfony
    $session->set('role', $_GET['role']);

    // ruleid: vygl.php.trustbound.session-trust-boundary-symfony
    $ctx->userSession->set('role', $_GET['role']);
}

function trustbound_session_trust_boundary_symfony_session_held_in_local($request, $registry): void
{
    // the session held in a local under another name is still the session store
    $store = $request->getSession();
    // ruleid: vygl.php.trustbound.session-trust-boundary-symfony
    $store->set('role', $_GET['role']);

    // so is the session resolved from the container by its service name
    // ruleid: vygl.php.trustbound.session-trust-boundary-symfony
    app('session')->set('role', $_GET['role']);

    // a local assigned from something that is not a session stays unreported
    $bag = $registry->lookup('prefs');
    // ok: vygl.php.trustbound.session-trust-boundary-symfony
    $bag->set('role', $_GET['role']);
}
