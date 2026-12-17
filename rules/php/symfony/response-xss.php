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

    // Set by the web server, not by the client.
    public function searchServerSetKey(Request $request)
    {
        $q = $_SERVER['DOCUMENT_ROOT'];

        // ok: vygl.php.symfony.response-xss
        return new Response("<h1>Results for " . $q . "</h1>");
    }

    // A request header is client input.
    public function searchClientHeaderKey(Request $request)
    {
        $q = $_SERVER['HTTP_X_ORIGINAL_URL'];

        // ruleid: vygl.php.symfony.response-xss
        return new Response("<h1>Results for " . $q . "</h1>");
    }

    // A parameter declared with a request type is request data under any name.
    public function searchTypedOtherName(Request $incoming)
    {
        $q = $incoming->query->get('q');

        // ruleid: vygl.php.symfony.response-xss
        return new Response("<h1>Results for " . $q . "</h1>");
    }

    // A registry / container / cache accessor is not request data.
    public function searchNonRequestReceiver(Request $request)
    {
        $q = $this->registry->query->get('q');

        // ok: vygl.php.symfony.response-xss
        return new Response("<h1>Results for " . $q . "</h1>");
    }

    // A request object held in a local under another name is still request data.
    public function searchRequestHeldInLocal(Request $request)
    {
        $held = $this->requestStack->getCurrentRequest();

        $q = $held->query->get('q');

        // ruleid: vygl.php.symfony.response-xss
        return new Response("<h1>Results for " . $q . "</h1>");
    }

    // So is the request resolved from the container by its service name.
    public function searchRequestFromContainer(Request $request)
    {
        $q = app('request')->query->get('q');

        // ruleid: vygl.php.symfony.response-xss
        return new Response("<h1>Results for " . $q . "</h1>");
    }

    // A local assigned from something that is not a request stays untracked.
    public function searchRegistryHeldInLocal(Request $request)
    {
        $held = $this->registry;

        $q = $held->query->get('q');

        // ok: vygl.php.symfony.response-xss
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
