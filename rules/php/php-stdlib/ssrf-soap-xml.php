<?php

// ---- SoapClient with tainted WSDL URL ----

function soap_tainted_wsdl(): void
{
    $wsdl = $_GET['wsdl'];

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
