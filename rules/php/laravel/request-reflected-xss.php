<?php

use Illuminate\Http\Request;
use Illuminate\Http\Response;

class SearchController
{
    public function search(Request $request)
    {
        $q = $request->input('q');

        // ruleid: vygl.php.laravel.request-reflected-xss
        echo "<h1>Results for " . $q . "</h1>";
    }

    public function show(Request $request)
    {
        $name = $request->get('name');

        // ruleid: vygl.php.laravel.request-reflected-xss
        printf("<p>Hello %s</p>", $name);
    }

    public function raw(Request $request)
    {
        $term = $request->query('term');

        // ruleid: vygl.php.laravel.request-reflected-xss
        return new Response("<div>" . $term . "</div>");
    }

    public function old(Request $request)
    {
        $val = $request->old('username');

        // ruleid: vygl.php.laravel.request-reflected-xss
        echo $val;
    }

    public function header(Request $request)
    {
        $ref = $request->header('Referer');

        // ruleid: vygl.php.laravel.request-reflected-xss
        die("<a href=\"$ref\">back</a>");
    }

    public function vprintf_sink(Request $request)
    {
        $data = $request->post('data');

        // ruleid: vygl.php.laravel.request-reflected-xss
        vprintf("<p>%s</p>", [$data]);
    }

    public function safeSanitized(Request $request)
    {
        $q = $request->input('q');

        // ok: vygl.php.laravel.request-reflected-xss
        echo "<h1>Results for " . e($q) . "</h1>";
    }

    public function safeHtmlSpecialChars(Request $request)
    {
        $name = $request->get('name');

        // ok: vygl.php.laravel.request-reflected-xss
        printf("<p>Hello %s</p>", htmlspecialchars($name, ENT_QUOTES, 'UTF-8'));
    }

    public function safeInt(Request $request)
    {
        $id = $request->query('id');

        // ok: vygl.php.laravel.request-reflected-xss
        echo intval($id);
    }

    public function safeStatic()
    {
        // ok: vygl.php.laravel.request-reflected-xss
        echo "<p>Welcome to Laravel</p>";
    }
}
