<?php

// ---- SoapClient with tainted WSDL URL ----

function soap_tainted_wsdl(): void
{
    $wsdl = $_GET['wsdl'];

    // ruleid: vygl.php.php-stdlib.ssrf-soap-xml
    $client = new SoapClient($wsdl, ['trace' => true]);
}

// Set by the web server, not by the client.
function soap_tainted_wsdlServerSetKey(): void
{
    $wsdl = $_SERVER['DOCUMENT_ROOT'];

    // ok: vygl.php.php-stdlib.ssrf-soap-xml
    $client = new SoapClient($wsdl, ['trace' => true]);
}

// A request header is client input.
function soap_tainted_wsdlClientHeaderKey(): void
{
    $wsdl = $_SERVER['HTTP_X_ORIGINAL_URL'];

    // ruleid: vygl.php.php-stdlib.ssrf-soap-xml
    $client = new SoapClient($wsdl, ['trace' => true]);
}

function soap_tainted_no_opts(): void
{
    $wsdl = $_POST['wsdl_url'];

    // ruleid: vygl.php.php-stdlib.ssrf-soap-xml
    $client = new SoapClient($wsdl);
}

// ---- simplexml_load_file ----

function load_feed(): void
{
    $url = $_GET['feed'];

    // ruleid: vygl.php.php-stdlib.ssrf-soap-xml
    $xml = simplexml_load_file($url);
}

// ---- DOMDocument::load ----

function dom_load_remote(): void
{
    $url = $_REQUEST['src'];
    $dom = new DOMDocument();

    // ruleid: vygl.php.php-stdlib.ssrf-soap-xml
    $dom->load($url);
}

// ---- XMLReader::open ----

function xmlreader_open(): void
{
    $url = $_GET['xml_url'];
    $reader = new XMLReader();

    // ruleid: vygl.php.php-stdlib.ssrf-soap-xml
    $reader->open($url);
}

// ---- safe: constant WSDL ----

function safe_static_soap(): void
{
    // ok: vygl.php.php-stdlib.ssrf-soap-xml
    $client = new SoapClient('https://services.example.com/api?wsdl', ['trace' => true]);
}

// ---- safe: constant simplexml ----

function safe_constant_simplexml(): void
{
    // ok: vygl.php.php-stdlib.ssrf-soap-xml
    $xml = simplexml_load_file('https://feeds.example.com/1.xml');
}

function ssrfq_ssrf_soap_xml_query_value_only(): void
{
    $base = 'https://api.example.com/v1/items';

    // ok: vygl.php.php-stdlib.ssrf-soap-xml
    $x = simplexml_load_file("{$base}?item={$_REQUEST['item']}");

    // ok: vygl.php.php-stdlib.ssrf-soap-xml
    $x = simplexml_load_file($base . "?id=" . $_GET['id']);

    // ok: vygl.php.php-stdlib.ssrf-soap-xml
    $x = simplexml_load_file($base . "/" . rawurlencode($_GET['name']));

    $id = $_GET['id'];
    // ok: vygl.php.php-stdlib.ssrf-soap-xml
    $x = simplexml_load_file("https://api.example.com/v1/items?page=1&id=$id");
}

function ssrfq_ssrf_soap_xml_tainted_base_with_query(): void
{
    // ruleid: vygl.php.php-stdlib.ssrf-soap-xml
    $x = simplexml_load_file($_GET['endpoint'] . "?id=" . $_GET['id']);

    // ruleid: vygl.php.php-stdlib.ssrf-soap-xml
    $x = simplexml_load_file("http://{$_GET['host']}/status?verbose=1");
}

function php_stdlib_ssrf_soap_xml_fixed_destination_tainted_payload($client, $handles): void
{
    // the destination is fixed; only the payload / options / handle comes from the request
    // ok: vygl.php.php-stdlib.ssrf-soap-xml
    $r1 = new SoapClient('https://svc.example.com/api?wsdl', ['login' => $_POST['user']]);

    // ruleid: vygl.php.php-stdlib.ssrf-soap-xml
    $r2 = new SoapClient($_POST['wsdl'], ['login' => 'svc']);
}
