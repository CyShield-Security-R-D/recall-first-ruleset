<?php

function parse_svg(string $svg): DOMDocument
{
    $dom = new DOMDocument();
    // ruleid: vygl.php.php-stdlib.xxe-libxml-entity-flags
    $dom->loadXML($svg, \LIBXML_NOENT | \LIBXML_DTDLOAD);
    return $dom;
}

function parse_feed(string $xml)
{
    // ruleid: vygl.php.php-stdlib.xxe-libxml-entity-flags
    return simplexml_load_string($xml, 'SimpleXMLElement', LIBXML_NOENT);
}

class Reader
{
    private DOMDocument $dom;

    public function read(string $content): void
    {
        // ruleid: vygl.php.php-stdlib.xxe-libxml-entity-flags
        $this->dom->loadXML($content, LIBXML_DTDLOAD);
    }

    public function readFile(string $path): void
    {
        // ruleid: vygl.php.php-stdlib.xxe-libxml-entity-flags
        $this->dom->load($path, LIBXML_NONET | LIBXML_NOENT);
    }

    public function readFileSimple(string $path)
    {
        // ruleid: vygl.php.php-stdlib.xxe-libxml-entity-flags
        return simplexml_load_file($path, 'SimpleXMLElement', LIBXML_NOCDATA | LIBXML_NOENT);
    }
}

function safe_default(string $xml)
{
    $dom = new DOMDocument();
    // ok: vygl.php.php-stdlib.xxe-libxml-entity-flags
    $dom->loadXML($xml);

    // ok: vygl.php.php-stdlib.xxe-libxml-entity-flags
    return simplexml_load_string($xml);
}

function safe_flags(string $xml)
{
    $dom = new DOMDocument();
    // flags that do not enable entity substitution or DTD loading
    // ok: vygl.php.php-stdlib.xxe-libxml-entity-flags
    $dom->loadXML($xml, LIBXML_NONET);

    // ok: vygl.php.php-stdlib.xxe-libxml-entity-flags
    $dom->loadXML($xml, LIBXML_NOBLANKS | LIBXML_NOCDATA | LIBXML_NOERROR);

    // ok: vygl.php.php-stdlib.xxe-libxml-entity-flags
    return simplexml_load_string($xml, 'SimpleXMLElement', LIBXML_NOCDATA);
}

function literal_document()
{
    $dom = new DOMDocument();
    // a document written in the source cannot carry an attacker's entity
    // ok: vygl.php.php-stdlib.xxe-libxml-entity-flags
    $dom->loadXML('<!DOCTYPE r [<!ENTITY a "b">]><r>&a;</r>', LIBXML_NOENT);

    // ok: vygl.php.php-stdlib.xxe-libxml-entity-flags
    $dom->load(__DIR__ . '/schema/base.xml', LIBXML_NOENT);

    // ok: vygl.php.php-stdlib.xxe-libxml-entity-flags
    return simplexml_load_string('<r/>', 'SimpleXMLElement', LIBXML_NOENT);
}

function cleared_flag($xml, $options)
{
    $dom = new DOMDocument();
    // a flag that is being cleared does not enable entity substitution
    // ok: vygl.php.php-stdlib.xxe-libxml-entity-flags
    $dom->loadXML($xml, $options & ~LIBXML_NOENT);

    // ... but clearing one flag while setting the other still does
    // ruleid: vygl.php.php-stdlib.xxe-libxml-entity-flags
    $dom->loadXML($xml, ($options & ~LIBXML_NOENT) | \LIBXML_DTDLOAD);
}
