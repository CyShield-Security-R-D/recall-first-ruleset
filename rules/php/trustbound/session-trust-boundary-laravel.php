<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use Illuminate\Support\Facades\Session;

class SessionController extends Controller
{
    // ---- session()->put() with $request->input() ----
    public function storeInput(Request $request)
    {
        // ruleid: vygl.php.trustbound.session-trust-boundary-laravel
        session()->put('role', $request->input('role'));
    }

    // A parameter declared with a request type is request data under any name.
    public function storeInputTypedOtherName(Request $incoming)
    {
        // ruleid: vygl.php.trustbound.session-trust-boundary-laravel
        session()->put('role', $incoming->input('role'));
    }

    // A registry / container / cache accessor is not request data.
    public function storeInputNonRequestReceiver(Request $request)
    {
        // ok: vygl.php.trustbound.session-trust-boundary-laravel
        session()->put('role', $this->registry->input('role'));
    }

    // A request object held in a local under another name is still request data.
    public function storeInputRequestHeldInLocal(Request $request)
    {
        $held = $this->requestStack->getCurrentRequest();

        // ruleid: vygl.php.trustbound.session-trust-boundary-laravel
        session()->put('role', $held->input('role'));
    }

    // So is the request resolved from the container by its service name.
    public function storeInputRequestFromContainer(Request $request)
    {
        // ruleid: vygl.php.trustbound.session-trust-boundary-laravel
        session()->put('role', app('request')->input('role'));
    }

    // A local assigned from something that is not a request stays untracked.
    public function storeInputRegistryHeldInLocal(Request $request)
    {
        $held = $this->registry;

        // ok: vygl.php.trustbound.session-trust-boundary-laravel
        session()->put('role', $held->input('role'));
    }

    // ---- session()->put() with $request->get() ----
    public function storeGet(Request $request)
    {
        // ruleid: vygl.php.trustbound.session-trust-boundary-laravel
        session()->put('username', $request->get('username'));
    }

    // ---- session()->put() with $request->query() ----
    public function storeQuery(Request $request)
    {
        $role = $request->query('role');
        // ruleid: vygl.php.trustbound.session-trust-boundary-laravel
        session()->put('role', $role);
    }

    // ---- session()->put() with $request->post() ----
    public function storePost(Request $request)
    {
        // ruleid: vygl.php.trustbound.session-trust-boundary-laravel
        session()->put('is_admin', $request->post('is_admin'));
    }

    // ---- session()->put() with request() helper ----
    public function storeHelper()
    {
        // ruleid: vygl.php.trustbound.session-trust-boundary-laravel
        session()->put('token', request('token'));
    }

    // ---- $request->session()->put() ----
    public function storeViaRequest(Request $request)
    {
        // ruleid: vygl.php.trustbound.session-trust-boundary-laravel
        $request->session()->put('perm', $request->input('perm'));
    }

    // ---- session()->flash() (still crosses trust boundary) ----
    public function flashRaw(Request $request)
    {
        // ruleid: vygl.php.trustbound.session-trust-boundary-laravel
        session()->flash('notice', $request->input('msg'));
    }

    // ---- session()->push() ----
    public function pushRaw(Request $request)
    {
        // ruleid: vygl.php.trustbound.session-trust-boundary-laravel
        session()->push('cart', $request->input('item'));
    }

    // ---- Session facade put() ----
    public function facadePut(Request $request)
    {
        // ruleid: vygl.php.trustbound.session-trust-boundary-laravel
        Session::put('user_role', $request->input('role'));
    }

    // ---- session() array helper form ----
    public function arrayHelper(Request $request)
    {
        // ruleid: vygl.php.trustbound.session-trust-boundary-laravel
        session(['return_url' => $request->input('url')]);
    }

    // ---- Via $request->header() ----
    public function storeHeader(Request $request)
    {
        // ruleid: vygl.php.trustbound.session-trust-boundary-laravel
        session()->put('client_ip', $request->header('X-Forwarded-For'));
    }

    // ---- Via $request->cookie() ----
    public function storeCookie(Request $request)
    {
        // ruleid: vygl.php.trustbound.session-trust-boundary-laravel
        session()->put('pref', $request->cookie('pref'));
    }

    // ---- Via $_GET superglobal ----
    public function storeSuperglobal()
    {
        // ruleid: vygl.php.trustbound.session-trust-boundary-laravel
        session()->put('lang', $_GET['lang']);
    }

    // Set by the web server, not by the client.
    public function storeSuperglobalServerSetKey()
    {
        // ok: vygl.php.trustbound.session-trust-boundary-laravel
        session()->put('lang', $_SERVER['DOCUMENT_ROOT']);
    }

    // A request header is client input.
    public function storeSuperglobalClientHeaderKey()
    {
        // ruleid: vygl.php.trustbound.session-trust-boundary-laravel
        session()->put('lang', $_SERVER['HTTP_X_ORIGINAL_URL']);
    }

    // ========================================================================
    // OK variants
    // ========================================================================

    // ---- ok: validated() result is safe ----
    public function safeValidated(Request $request)
    {
        $data = $request->validate(['lang' => 'required|in:en,fr,de']);
        // ok: vygl.php.trustbound.session-trust-boundary-laravel
        session()->put('lang', $data['lang']);
    }

    // ---- ok: intval cast ----
    public function safeCast(Request $request)
    {
        // ok: vygl.php.trustbound.session-trust-boundary-laravel
        session()->put('page', intval($request->input('page')));
    }

    // ---- ok: server-derived value (Auth::id()) ----
    public function safeAuthId()
    {
        // ok: vygl.php.trustbound.session-trust-boundary-laravel
        session()->put('user_id', auth()->id());
    }

    // ---- ok: constant value ----
    public function safeConstant()
    {
        // ok: vygl.php.trustbound.session-trust-boundary-laravel
        session()->put('app_version', '1.2.3');
    }
}

function trustbound_session_trust_boundary_laravel_non_session_receiver($response, $cache): void
{
    // a response header bag / cache / registry is not the session store
    // ok: vygl.php.trustbound.session-trust-boundary-laravel
    $response->headers->put('X-Role', $_GET['role']);

    // ok: vygl.php.trustbound.session-trust-boundary-laravel
    $cache->put('role', $_GET['role']);
}

function trustbound_session_trust_boundary_laravel_session_receiver($session, $ctx): void
{
    // ruleid: vygl.php.trustbound.session-trust-boundary-laravel
    $session->put('role', $_GET['role']);

    // ruleid: vygl.php.trustbound.session-trust-boundary-laravel
    $ctx->userSession->put('role', $_GET['role']);
}

function trustbound_session_trust_boundary_laravel_session_held_in_local($request, $registry): void
{
    // the session held in a local under another name is still the session store
    $store = $request->getSession();
    // ruleid: vygl.php.trustbound.session-trust-boundary-laravel
    $store->put('role', $_GET['role']);

    // so is the session resolved from the container by its service name
    // ruleid: vygl.php.trustbound.session-trust-boundary-laravel
    app('session')->put('role', $_GET['role']);

    // a local assigned from something that is not a session stays unreported
    $bag = $registry->lookup('prefs');
    // ok: vygl.php.trustbound.session-trust-boundary-laravel
    $bag->put('role', $_GET['role']);
}
