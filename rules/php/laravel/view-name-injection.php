<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use Illuminate\Support\Facades\View;

class PageController extends Controller
{
    public function render(Request $request)
    {
        $page = $request->input('page');

        // ruleid: vygl.php.laravel.view-name-injection
        return view($page);
    }

    // A parameter declared with a request type is request data under any name.
    public function renderTypedOtherName(Request $incoming)
    {
        $page = $incoming->input('page');

        // ruleid: vygl.php.laravel.view-name-injection
        return view($page);
    }

    // A registry / container / cache accessor is not request data.
    public function renderNonRequestReceiver(Request $request)
    {
        $page = $this->registry->input('page');

        // ok: vygl.php.laravel.view-name-injection
        return view($page);
    }

    // A request object held in a local under another name is still request data.
    public function renderRequestHeldInLocal(Request $request)
    {
        $held = $this->requestStack->getCurrentRequest();

        $page = $held->input('page');

        // ruleid: vygl.php.laravel.view-name-injection
        return view($page);
    }

    // So is the request resolved from the container by its service name.
    public function renderRequestFromContainer(Request $request)
    {
        $page = app('request')->input('page');

        // ruleid: vygl.php.laravel.view-name-injection
        return view($page);
    }

    // A local assigned from something that is not a request stays untracked.
    public function renderRegistryHeldInLocal(Request $request)
    {
        $held = $this->registry;

        $page = $held->input('page');

        // ok: vygl.php.laravel.view-name-injection
        return view($page);
    }

    public function make(Request $request)
    {
        // ruleid: vygl.php.laravel.view-name-injection
        return View::make($request->query('template'), ['user' => 'x']);
    }

    public function safeAllowlist(Request $request)
    {
        $pages = ['home' => 'pages.home', 'about' => 'pages.about'];
        $view = $pages[$request->input('page')] ?? abort(404);

        // ok: vygl.php.laravel.view-name-injection
        return view($view);
    }

    public function safeStatic(Request $request)
    {
        // ok: vygl.php.laravel.view-name-injection
        return view('pages.home', ['name' => $request->input('name')]);
    }
}
