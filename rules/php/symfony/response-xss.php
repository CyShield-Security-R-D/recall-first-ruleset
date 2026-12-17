<?php

use Symfony\Component\HttpFoundation\Request;
use Symfony\Component\HttpFoundation\Response;

class SearchController
{
    public function search(Request $request)
    {
        $q = $request->query->get('q');

        // ruleid: vygl.php.symfony.response-xss
        return new Response("<h1>Results for " . $q . "</h1>");
    }

    public function show(Request $request)
    {
        $name = $request->get('name');

        // ruleid: vygl.php.symfony.response-xss
        echo "<p>Hello " . $name . "</p>";
    }

    public function header(Request $request)
    {
        $ref = $request->headers->get('Referer');

        // ruleid: vygl.php.symfony.response-xss
        printf('<a href="%s">back</a>', $ref);
    }

    public function cookie(Request $request)
    {
        $pref = $request->cookies->get('theme');

        $response = new Response();
        // ruleid: vygl.php.symfony.response-xss
        $response->setContent($pref);
        return $response;
    }

    public function postBody(Request $request)
    {
        $body = $request->getContent();

        // ruleid: vygl.php.symfony.response-xss
        echo $body;
    }

    public function safeSanitized(Request $request)
    {
        $q = $request->query->get('q');

        // ok: vygl.php.symfony.response-xss
        return new Response("<h1>Results for " . htmlspecialchars($q, ENT_QUOTES, 'UTF-8') . "</h1>");
    }

    public function safeInt(Request $request)
    {
        $id = $request->query->get('id');

        // ok: vygl.php.symfony.response-xss
        echo intval($id);
    }

    public function safeStatic()
    {
        // ok: vygl.php.symfony.response-xss
        echo "<p>Welcome to Symfony</p>";
    }
}
