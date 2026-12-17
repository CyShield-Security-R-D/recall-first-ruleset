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

    // A parameter declared with a request type is request data under any name.
    public function backTypedOtherName(Request $incoming)
    {
        // ruleid: vygl.php.laravel.open-redirect
        return redirect($incoming->input('next'));
    }

    // A registry / container / cache accessor is not request data.
    public function backNonRequestReceiver(Request $request)
    {
        // ok: vygl.php.laravel.open-redirect
        return redirect($this->registry->input('next'));
    }

    // A request object held in a local under another name is still request data.
    public function backRequestHeldInLocal(Request $request)
    {
        $held = $this->requestStack->getCurrentRequest();

        // ruleid: vygl.php.laravel.open-redirect
        return redirect($held->input('next'));
    }

    // So is the request resolved from the container by its service name.
    public function backRequestFromContainer(Request $request)
    {
        // ruleid: vygl.php.laravel.open-redirect
        return redirect(app('request')->input('next'));
    }

    // A local assigned from something that is not a request stays untracked.
    public function backRegistryHeldInLocal(Request $request)
    {
        $held = $this->registry;

        // ok: vygl.php.laravel.open-redirect
        return redirect($held->input('next'));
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
