<?php

use Illuminate\Support\HtmlString;
use Illuminate\Support\Str;

class ProfileController
{
    public function show(\Illuminate\Http\Request $request)
    {
        $bio = $request->input('bio');

        // ruleid: vygl.php.laravel.htmlstring-xss
        $html = new HtmlString($bio);
    }

    public function edit(\Illuminate\Http\Request $request)
    {
        $name = $request->get('name');

        // ruleid: vygl.php.laravel.htmlstring-xss
        $label = Str::of($name)->toHtmlString();
    }

    public function update(\Illuminate\Http\Request $request)
    {
        $title = $request->query('title');

        // ruleid: vygl.php.laravel.htmlstring-xss
        return new \Illuminate\Support\HtmlString($title);
    }

    public function safeBio(\Illuminate\Http\Request $request)
    {
        $bio = $request->input('bio');

        // ok: vygl.php.laravel.htmlstring-xss
        $html = new HtmlString(e($bio));
    }

    public function safeStatic()
    {
        // ok: vygl.php.laravel.htmlstring-xss
        $html = new HtmlString('<strong>Welcome</strong>');
    }

    public function safeEncoded(\Illuminate\Http\Request $request)
    {
        $name = $request->get('name');

        // ok: vygl.php.laravel.htmlstring-xss
        $label = Str::of(htmlspecialchars($name, ENT_QUOTES, 'UTF-8'))->toHtmlString();
    }
}
