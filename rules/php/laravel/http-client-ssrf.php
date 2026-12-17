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

    // A parameter declared with a request type is request data under any name.
    public function fetchTypedOtherName(Request $incoming)
    {
        $url = $incoming->input('url');

        // ruleid: vygl.php.laravel.http-client-ssrf
        $response = Http::get($url);

        return $response->body();
    }

    // A registry / container / cache accessor is not request data.
    public function fetchNonRequestReceiver(Request $request)
    {
        $url = $this->registry->input('url');

        // ok: vygl.php.laravel.http-client-ssrf
        $response = Http::get($url);

        return $response->body();
    }

    // A request object held in a local under another name is still request data.
    public function fetchRequestHeldInLocal(Request $request)
    {
        $held = $this->requestStack->getCurrentRequest();

        $url = $held->input('url');

        // ruleid: vygl.php.laravel.http-client-ssrf
        $response = Http::get($url);

        return $response->body();
    }

    // So is the request resolved from the container by its service name.
    public function fetchRequestFromContainer(Request $request)
    {
        $url = app('request')->input('url');

        // ruleid: vygl.php.laravel.http-client-ssrf
        $response = Http::get($url);

        return $response->body();
    }

    // A local assigned from something that is not a request stays untracked.
    public function fetchRegistryHeldInLocal(Request $request)
    {
        $held = $this->registry;

        $url = $held->input('url');

        // ok: vygl.php.laravel.http-client-ssrf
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

    // Set by the web server, not by the client.
    public function fetchGlobalServerSetKey()
    {
        // ok: vygl.php.laravel.http-client-ssrf
        return Http::get($_SERVER['DOCUMENT_ROOT']);
    }

    // A request header is client input.
    public function fetchGlobalClientHeaderKey()
    {
        // ruleid: vygl.php.laravel.http-client-ssrf
        return Http::get($_SERVER['HTTP_X_ORIGINAL_URL']);
    }

    // ---- safe: constant URL (no taint flows in) ----
    public function safeStatic()
    {
        $url = 'https://api.github.com/zen';
        // ok: vygl.php.laravel.http-client-ssrf
        return Http::get($url);
    }
}

function ssrfq_http_client_ssrf_query_value_only(): void
{
    $base = 'https://api.example.com/v1/items';

    // ok: vygl.php.laravel.http-client-ssrf
    $r = Http::get("{$base}?item={$_REQUEST['item']}");

    // ok: vygl.php.laravel.http-client-ssrf
    $r = Http::get($base . "?id=" . $_GET['id']);

    // ok: vygl.php.laravel.http-client-ssrf
    $r = Http::get($base . "/" . rawurlencode($_GET['name']));

    $id = $_GET['id'];
    // ok: vygl.php.laravel.http-client-ssrf
    $r = Http::get("https://api.example.com/v1/items?page=1&id=$id");
}

function ssrfq_http_client_ssrf_tainted_base_with_query(): void
{
    // ruleid: vygl.php.laravel.http-client-ssrf
    $r = Http::get($_GET['endpoint'] . "?id=" . $_GET['id']);

    // ruleid: vygl.php.laravel.http-client-ssrf
    $r = Http::get("http://{$_GET['host']}/status?verbose=1");
}

function laravel_http_client_ssrf_fixed_destination_tainted_payload($client, $handles): void
{
    // the destination is fixed; only the payload / options / handle comes from the request
    // ok: vygl.php.laravel.http-client-ssrf
    $r1 = Http::post('https://api.example.com/hook', ['q' => $_POST['q']]);

    // ruleid: vygl.php.laravel.http-client-ssrf
    $r2 = Http::post($_POST['hook'], ['q' => 'ping']);
}

function laravel_http_client_ssrf_tainted_base_url(): void
{
    // the base URL comes from the request although the call's own URL is a constant path
    // ruleid: vygl.php.laravel.http-client-ssrf
    $r1 = Http::baseUrl($_GET['host'])->get('/status');

    // ruleid: vygl.php.laravel.http-client-ssrf
    $client = new \GuzzleHttp\Client(['base_uri' => $_GET['host'], 'timeout' => 2]);
    $r2 = $client->request('GET', '/status');

    // ok: vygl.php.laravel.http-client-ssrf
    $fixed = new \GuzzleHttp\Client(['base_uri' => 'https://api.example.com', 'headers' => ['X-Tenant' => $_GET['tenant']]]);
    // ok: vygl.php.laravel.http-client-ssrf
    $r3 = $fixed->request('GET', '/status');
}
