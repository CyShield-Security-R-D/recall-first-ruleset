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
