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
