<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use Illuminate\Support\Facades\Http;
use GuzzleHttp\Client as GuzzleClient;

class WebhookController extends Controller
{
    // ---- Laravel Http::get ----
    public function fetch(Request $request)
    {
        $url = $request->input('url');

        // ruleid: vygl.php.laravel.http-client-ssrf
        $response = Http::get($url);

        return $response->body();
    }

    // ---- Http::post ----
    public function relay(Request $request)
    {
        // ruleid: vygl.php.laravel.http-client-ssrf
        return Http::post($request->query('endpoint'), ['ping' => true]);
    }

    // ---- Http::put ----
    public function update(Request $request)
    {
        $endpoint = $request->input('endpoint');

        // ruleid: vygl.php.laravel.http-client-ssrf
        return Http::put($endpoint, ['data' => 'value']);
    }

    // ---- Http::patch ----
    public function patch(Request $request)
    {
        $endpoint = $request->input('endpoint');
        // ruleid: vygl.php.laravel.http-client-ssrf
        return Http::patch($endpoint, ['field' => 'val']);
    }

    // ---- Http::delete ----
    public function remove(Request $request)
    {
        $endpoint = $request->input('endpoint');

        // ruleid: vygl.php.laravel.http-client-ssrf
        return Http::delete($endpoint);
    }

    // ---- Chained fluent builder ----
    public function withOptions(Request $request)
    {
        $url = $request->input('url');

        // ruleid: vygl.php.laravel.http-client-ssrf
        return Http::withHeaders(['X-Token' => 'abc'])->get($url);
    }

    // ---- Guzzle request ----
    public function guzzleRequest(Request $request)
    {
        $url = $request->input('url');
        $client = new GuzzleClient();

        // ruleid: vygl.php.laravel.http-client-ssrf
        $response = $client->request('GET', $url);

        return $response->getBody()->getContents();
    }

    // ---- Guzzle async ----
    public function guzzleAsync(Request $request)
    {
        $url = $request->query('url');
        $client = new GuzzleClient();

        // ruleid: vygl.php.laravel.http-client-ssrf
        $promise = $client->requestAsync('GET', $url);
        $promise->wait();
    }

    // ---- file_get_contents with URL ----
    public function fetchRaw(Request $request)
    {
        $url = $request->input('src');

        // ruleid: vygl.php.laravel.http-client-ssrf
        return file_get_contents($url);
    }

    // ---- From $_GET superglobal ----
    public function fetchGlobal()
    {
        // ruleid: vygl.php.laravel.http-client-ssrf
        return Http::get($_GET['url']);
    }

    // ---- safe: constant URL (no taint flows in) ----
    public function safeStatic()
    {
        $url = 'https://api.github.com/zen';
        // ok: vygl.php.laravel.http-client-ssrf
        return Http::get($url);
    }
}
