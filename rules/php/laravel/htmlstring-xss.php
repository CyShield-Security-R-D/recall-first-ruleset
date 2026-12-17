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

    // Set by the web server, not by the client.
    public function showServerSetKey(\Illuminate\Http\Request $request)
    {
        $bio = $_SERVER['DOCUMENT_ROOT'];

        // ok: vygl.php.laravel.htmlstring-xss
        $html = new HtmlString($bio);
    }

    // A request header is client input.
    public function showClientHeaderKey(\Illuminate\Http\Request $request)
    {
        $bio = $_SERVER['HTTP_X_ORIGINAL_URL'];

        // ruleid: vygl.php.laravel.htmlstring-xss
        $html = new HtmlString($bio);
    }

    // A parameter declared with a request type is request data under any name.
    public function showTypedOtherName(\Illuminate\Http\Request $incoming)
    {
        $bio = $incoming->input('bio');

        // ruleid: vygl.php.laravel.htmlstring-xss
        $html = new HtmlString($bio);
    }

    // A registry / container / cache accessor is not request data.
    public function showNonRequestReceiver(\Illuminate\Http\Request $request)
    {
        $bio = $this->registry->input('bio');

        // ok: vygl.php.laravel.htmlstring-xss
        $html = new HtmlString($bio);
    }

    // A request object held in a local under another name is still request data.
    public function showRequestHeldInLocal(\Illuminate\Http\Request $request)
    {
        $held = $this->requestStack->getCurrentRequest();

        $bio = $held->input('bio');

        // ruleid: vygl.php.laravel.htmlstring-xss
        $html = new HtmlString($bio);
    }

    // So is the request resolved from the container by its service name.
    public function showRequestFromContainer(\Illuminate\Http\Request $request)
    {
        $bio = app('request')->input('bio');

        // ruleid: vygl.php.laravel.htmlstring-xss
        $html = new HtmlString($bio);
    }

    // A local assigned from something that is not a request stays untracked.
    public function showRegistryHeldInLocal(\Illuminate\Http\Request $request)
    {
        $held = $this->registry;

        $bio = $held->input('bio');

        // ok: vygl.php.laravel.htmlstring-xss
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
