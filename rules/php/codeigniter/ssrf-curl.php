<?php

class FetchController extends CI_Controller
{
    public function proxy()
    {
        $url = $this->input->get('url');
        $ch = curl_init();

        // ruleid: vygl.php.codeigniter.ssrf-curl
        curl_setopt($ch, CURLOPT_URL, $url);
        curl_exec($ch);
    }

    // Set by the web server, not by the client.
    public function proxyServerSetKey()
    {
        $url = $_SERVER['DOCUMENT_ROOT'];
        $ch = curl_init();

        // ok: vygl.php.codeigniter.ssrf-curl
        curl_setopt($ch, CURLOPT_URL, $url);
        curl_exec($ch);
    }

    // A request header is client input.
    public function proxyClientHeaderKey()
    {
        $url = $_SERVER['HTTP_X_ORIGINAL_URL'];
        $ch = curl_init();

        // ruleid: vygl.php.codeigniter.ssrf-curl
        curl_setopt($ch, CURLOPT_URL, $url);
        curl_exec($ch);
    }

    public function proxyInit()
    {
        $url = $this->input->post('target');

        // ruleid: vygl.php.codeigniter.ssrf-curl
        $ch = curl_init($url);
        curl_exec($ch);
    }

    public function proxySetoptArray()
    {
        $url = $this->input->get('url');
        $ch = curl_init();

        // ruleid: vygl.php.codeigniter.ssrf-curl
        curl_setopt_array($ch, [CURLOPT_URL => $url, CURLOPT_RETURNTRANSFER => true]);
        curl_exec($ch);
    }

    public function preview()
    {
        $target = $this->input->post('target');

        // ruleid: vygl.php.codeigniter.ssrf-curl
        $body = file_get_contents($target);

        echo html_escape($body);
    }

    public function proxyFopen()
    {
        $url = $this->input->get('url');

        // ruleid: vygl.php.codeigniter.ssrf-curl
        $fh = fopen($url, 'r');
    }

    public function proxyGetHeaders()
    {
        $url = $this->request->getGet('url');

        // ruleid: vygl.php.codeigniter.ssrf-curl
        $headers = get_headers($url);
    }

    public function proxySocket()
    {
        $host = $this->input->get('host');

        // ruleid: vygl.php.codeigniter.ssrf-curl
        $sock = fsockopen($host, 80);
    }

    public function ci4Client()
    {
        $url = $this->request->getGet('u');
        $client = \Config\Services::curlrequest();

        // ruleid: vygl.php.codeigniter.ssrf-curl
        $resp = $client->get($url);
    }

    public function ci4PostViaRequest()
    {
        $url = $this->request->getPost('endpoint');
        $client = \Config\Services::curlrequest();

        // ruleid: vygl.php.codeigniter.ssrf-curl
        $resp = $client->request('POST', $url, ['json' => ['event' => 'ping']]);
    }

    public function ci4Request()
    {
        $url = $this->request->getVar('target');
        $client = \Config\Services::curlrequest();

        // ruleid: vygl.php.codeigniter.ssrf-curl
        $resp = $client->request('GET', $url);
    }

    public function fromCookie()
    {
        $url = $this->input->cookie('redirect_url');
        $ch = curl_init();

        // ruleid: vygl.php.codeigniter.ssrf-curl
        curl_setopt($ch, CURLOPT_URL, $url);
        curl_exec($ch);
    }

    public function safeAllowlist()
    {
        $hosts = ['a' => 'https://api.example.com', 'b' => 'https://cdn.example.com'];
        $url = $hosts[$this->input->get('host')] ?? 'https://api.example.com';

        $ch = curl_init();
        // ok: vygl.php.codeigniter.ssrf-curl
        curl_setopt($ch, CURLOPT_URL, $url);
    }

    public function safeStatic()
    {
        $ch = curl_init();
        // ok: vygl.php.codeigniter.ssrf-curl
        curl_setopt($ch, CURLOPT_URL, 'https://api.example.com/status');
    }
}

function ssrfq_ssrf_curl_query_value_only(): void
{
    $base = 'https://api.example.com/v1/items';

    // ok: vygl.php.codeigniter.ssrf-curl
    $ch = curl_init("{$base}?item={$_REQUEST['item']}");

    // ok: vygl.php.codeigniter.ssrf-curl
    $ch = curl_init($base . "?id=" . $_GET['id']);

    // ok: vygl.php.codeigniter.ssrf-curl
    $ch = curl_init($base . "/" . rawurlencode($_GET['name']));

    $id = $_GET['id'];
    // ok: vygl.php.codeigniter.ssrf-curl
    $ch = curl_init("https://api.example.com/v1/items?page=1&id=$id");
}

function ssrfq_ssrf_curl_tainted_base_with_query(): void
{
    // ruleid: vygl.php.codeigniter.ssrf-curl
    $ch = curl_init($_GET['endpoint'] . "?id=" . $_GET['id']);

    // ruleid: vygl.php.codeigniter.ssrf-curl
    $ch = curl_init("http://{$_GET['host']}/status?verbose=1");
}

class SsrfReceiverBinding extends BaseController
{
    public function containerLookup()
    {
        $name = $this->request->getGet('plugin');

        // ok: vygl.php.codeigniter.ssrf-curl
        $plugin = $this->getServiceManager()->get('PluginManager')->get($name);

        // ok: vygl.php.codeigniter.ssrf-curl
        $cached = $this->cache->get($name);
        return $plugin;
    }

    public function databaseWrapperIsNotARequest()
    {
        // ok: vygl.php.codeigniter.ssrf-curl
        $id = Model::getContainer()->get('database')->getVar('SELECT MAX(id) FROM forms');
        return $id;
    }

    public function servicesClient()
    {
        $url = $this->request->getGet('u');

        // ruleid: vygl.php.codeigniter.ssrf-curl
        return \Config\Services::curlrequest()->get($url);
    }

    public function localRequestObject()
    {
        $request = \Config\Services::request();
        $httpClient = \Config\Services::curlrequest();

        // ruleid: vygl.php.codeigniter.ssrf-curl
        return $httpClient->request('GET', $request->getVar('target'));
    }
}

function codeigniter_ssrf_curl_fixed_destination_tainted_payload($client, $handles): void
{
    // the destination is fixed; only the payload / options / handle comes from the request
    // ok: vygl.php.codeigniter.ssrf-curl
    $r1 = file_get_contents('https://api.example.com/hook', false, stream_context_create(['http' => ['method' => 'POST', 'content' => $_POST['payload']]]));

    // ruleid: vygl.php.codeigniter.ssrf-curl
    $r2 = file_get_contents($_POST['hook'], false, stream_context_create(['http' => ['method' => 'POST', 'content' => 'ping']]));
}

function codeigniter_ssrf_curl_client_receiver_shapes($db, $cache): void
{
    $target = $_GET['target'];

    // a client constructed in place
    // ruleid: vygl.php.codeigniter.ssrf-curl
    $r1 = (new \GuzzleHttp\Client())->get($target);

    // a client held in a local under an unrelated name
    $svc = \Config\Services::curlrequest();
    // ruleid: vygl.php.codeigniter.ssrf-curl
    $r2 = $svc->get($target);

    // the base URI of the client comes from the request
    // ruleid: vygl.php.codeigniter.ssrf-curl
    $scoped = \Config\Services::curlrequest(['baseURI' => $target]);

    // a query builder / cache held in a local is still not an HTTP client
    $builder = $db->table('items');
    // ok: vygl.php.codeigniter.ssrf-curl
    $rows = $builder->get($target);
    // ok: vygl.php.codeigniter.ssrf-curl
    $hit = $cache->get($target);
}

function codeigniter_ssrf_curl_request_held_in_local(): void
{
    $rq = service('request');
    // ruleid: vygl.php.codeigniter.ssrf-curl
    $r1 = file_get_contents($rq->getVar('target'));

    $bag = service('registry');
    // ok: vygl.php.codeigniter.ssrf-curl
    $r2 = file_get_contents($bag->getVar('target'));
}
