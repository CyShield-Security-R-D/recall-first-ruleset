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
