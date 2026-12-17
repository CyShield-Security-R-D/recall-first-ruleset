<?php

namespace App\Controller;

use Symfony\Contracts\HttpClient\HttpClientInterface;
use Symfony\Component\HttpFoundation\Request;
use Symfony\Component\HttpFoundation\Response;
use Symfony\Bundle\FrameworkBundle\Controller\AbstractController;

class WebhookController extends AbstractController
{
    // ---- Symfony HttpClient via query string ----
    public function fetch(Request $request, HttpClientInterface $client): Response
    {
        $url = $request->query->get('url');

        // ruleid: vygl.php.symfony.httpclient-ssrf
        $response = $client->request('GET', $url);

        return new Response($response->getContent());
    }

    // Set by the web server, not by the client.
    public function fetchServerSetKey(Request $request, HttpClientInterface $client): Response
    {
        $url = $_SERVER['DOCUMENT_ROOT'];

        // ok: vygl.php.symfony.httpclient-ssrf
        $response = $client->request('GET', $url);

        return new Response($response->getContent());
    }

    // A request header is client input.
    public function fetchClientHeaderKey(Request $request, HttpClientInterface $client): Response
    {
        $url = $_SERVER['HTTP_X_ORIGINAL_URL'];

        // ruleid: vygl.php.symfony.httpclient-ssrf
        $response = $client->request('GET', $url);

        return new Response($response->getContent());
    }

    // ---- Symfony HttpClient via POST body ----
    public function fetchPost(Request $request, HttpClientInterface $client): Response
    {
        $url = $request->request->get('target');

        // ruleid: vygl.php.symfony.httpclient-ssrf
        $response = $client->request('POST', $url, ['json' => []]);

        return new Response($response->getContent());
    }

    // ---- Symfony HttpClient via header (webhook forwarding) ----
    public function fetchViaHeader(Request $request, HttpClientInterface $client): Response
    {
        $url = $request->headers->get('X-Callback-Url');

        // ruleid: vygl.php.symfony.httpclient-ssrf
        $response = $client->request('GET', $url);

        return new Response($response->getContent());
    }

    // ---- curl_setopt ----
    public function proxy(Request $request): Response
    {
        $url = $request->request->get('target');
        $ch = curl_init();

        // ruleid: vygl.php.symfony.httpclient-ssrf
        curl_setopt($ch, CURLOPT_URL, $url);
        $out = curl_exec($ch);

        return new Response($out);
    }

    // A parameter declared with a request type is request data under any name.
    public function proxyTypedOtherName(Request $incoming): Response
    {
        $url = $incoming->request->get('target');
        $ch = curl_init();

        // ruleid: vygl.php.symfony.httpclient-ssrf
        curl_setopt($ch, CURLOPT_URL, $url);
        $out = curl_exec($ch);

        return new Response($out);
    }

    // A registry / container / cache accessor is not request data.
    public function proxyNonRequestReceiver(Request $request): Response
    {
        $url = $this->registry->get('target');
        $ch = curl_init();

        // ok: vygl.php.symfony.httpclient-ssrf
        curl_setopt($ch, CURLOPT_URL, $url);
        $out = curl_exec($ch);

        return new Response($out);
    }

    // A request object held in a local under another name is still request data.
    public function proxyRequestHeldInLocal(Request $request): Response
    {
        $held = $this->requestStack->getCurrentRequest();

        $url = $held->get('target');
        $ch = curl_init();

        // ruleid: vygl.php.symfony.httpclient-ssrf
        curl_setopt($ch, CURLOPT_URL, $url);
        $out = curl_exec($ch);

        return new Response($out);
    }

    // So is the request resolved from the container by its service name.
    public function proxyRequestFromContainer(Request $request): Response
    {
        $url = app('request')->get('target');
        $ch = curl_init();

        // ruleid: vygl.php.symfony.httpclient-ssrf
        curl_setopt($ch, CURLOPT_URL, $url);
        $out = curl_exec($ch);

        return new Response($out);
    }

    // A local assigned from something that is not a request stays untracked.
    public function proxyRegistryHeldInLocal(Request $request): Response
    {
        $held = $this->registry;

        $url = $held->get('target');
        $ch = curl_init();

        // ok: vygl.php.symfony.httpclient-ssrf
        curl_setopt($ch, CURLOPT_URL, $url);
        $out = curl_exec($ch);

        return new Response($out);
    }

    // ---- curl_init ----
    public function curlInit(Request $request): Response
    {
        $url = $request->query->get('url');

        // ruleid: vygl.php.symfony.httpclient-ssrf
        $ch = curl_init($url);
        curl_exec($ch);

        return new Response('done');
    }

    // ---- file_get_contents ----
    public function fileGet(Request $request): Response
    {
        $url = $request->query->get('src');

        // ruleid: vygl.php.symfony.httpclient-ssrf
        $body = file_get_contents($url);

        return new Response($body);
    }

    // ---- fsockopen ----
    public function socketFetch(Request $request): Response
    {
        $host = $request->query->get('host');

        // ruleid: vygl.php.symfony.httpclient-ssrf
        $sock = fsockopen($host, 80);

        return new Response('connected');
    }

    // ---- safe: constant URL ----
    public function safe(Request $request, HttpClientInterface $client): Response
    {
        // ok: vygl.php.symfony.httpclient-ssrf
        $response = $client->request('GET', 'https://api.partner.example.com/status');

        return new Response($response->getContent());
    }
}

function ssrfq_httpclient_ssrf_query_value_only(): void
{
    $base = 'https://api.example.com/v1/items';

    // ok: vygl.php.symfony.httpclient-ssrf
    $r = $client->request("GET", "{$base}?item={$_REQUEST['item']}");

    // ok: vygl.php.symfony.httpclient-ssrf
    $r = $client->request("GET", $base . "?id=" . $_GET['id']);

    // ok: vygl.php.symfony.httpclient-ssrf
    $r = $client->request("GET", $base . "/" . rawurlencode($_GET['name']));

    $id = $_GET['id'];
    // ok: vygl.php.symfony.httpclient-ssrf
    $r = $client->request("GET", "https://api.example.com/v1/items?page=1&id=$id");
}

function ssrfq_httpclient_ssrf_tainted_base_with_query(): void
{
    // ruleid: vygl.php.symfony.httpclient-ssrf
    $r = $client->request("GET", $_GET['endpoint'] . "?id=" . $_GET['id']);

    // ruleid: vygl.php.symfony.httpclient-ssrf
    $r = $client->request("GET", "http://{$_GET['host']}/status?verbose=1");
}

function symfony_httpclient_ssrf_fixed_destination_tainted_payload($client, $handles): void
{
    // the destination is fixed; only the payload / options / handle comes from the request
    // ok: vygl.php.symfony.httpclient-ssrf
    $r1 = $client->request('POST', 'https://api.example.com/hook', ['json' => ['q' => $_POST['q']]]);

    // ruleid: vygl.php.symfony.httpclient-ssrf
    $r2 = $client->request('POST', $_POST['hook'], ['json' => ['q' => 'ping']]);
}

function symfony_httpclient_ssrf_tainted_base_uri($client): void
{
    // the base URI comes from the request although the call's own URL is a constant path
    // ruleid: vygl.php.symfony.httpclient-ssrf
    $r1 = $client->request('GET', '/status', ['base_uri' => $_GET['host']]);

    // ruleid: vygl.php.symfony.httpclient-ssrf
    $scoped = $client->withOptions(['base_uri' => $_GET['host']]);

    // ok: vygl.php.symfony.httpclient-ssrf
    $r2 = $client->request('GET', '/status', ['base_uri' => 'https://api.example.com', 'query' => ['q' => $_GET['q']]]);
}
