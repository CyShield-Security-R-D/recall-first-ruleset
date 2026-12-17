<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;

class StateController extends Controller
{
    public function restore(Request $request)
    {
        $blob = $request->input('state');

        // ruleid: vygl.php.laravel.unserialize-untrusted
        $state = unserialize($blob);

        return $state;
    }

    public function fromCookie(Request $request)
    {
        // ruleid: vygl.php.laravel.unserialize-untrusted
        $prefs = unserialize($request->cookie('prefs'));

        return $prefs;
    }

    public function safeJson(Request $request)
    {
        $blob = $request->input('state');

        // ok: vygl.php.laravel.unserialize-untrusted
        $state = json_decode($blob, true);

        return $state;
    }

    public function safeNoClasses(Request $request)
    {
        $blob = $request->input('state');

        // ok: vygl.php.laravel.unserialize-untrusted
        $state = unserialize($blob, ['allowed_classes' => false]);

        return $state;
    }
}
