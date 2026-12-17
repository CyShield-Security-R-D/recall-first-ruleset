<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use Illuminate\Support\Facades\Redirect;

class RedirectController extends Controller
{
    public function back(Request $request)
    {
        // ruleid: vygl.php.laravel.open-redirect
        return redirect($request->input('next'));
    }

    public function go(Request $request)
    {
        $target = $request->query('url');

        // ruleid: vygl.php.laravel.open-redirect
        return Redirect::to($target);
    }

    public function away(Request $request)
    {
        // ruleid: vygl.php.laravel.open-redirect
        return redirect()->away($request->get('return_to'));
    }

    public function safeRoute(Request $request)
    {
        // ok: vygl.php.laravel.open-redirect
        return redirect()->route('dashboard');
    }

    public function safeAllowlist(Request $request)
    {
        $allowed = ['home' => '/home', 'profile' => '/profile'];
        $dest = $allowed[$request->input('next')] ?? '/home';

        // ok: vygl.php.laravel.open-redirect
        return redirect($dest);
    }
}
