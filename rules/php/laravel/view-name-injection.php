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
