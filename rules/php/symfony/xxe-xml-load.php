<?php

namespace App\Controller;

use DOMDocument;
use Symfony\Component\HttpFoundation\Request;
use Symfony\Component\HttpFoundation\Response;
use Symfony\Bundle\FrameworkBundle\Controller\AbstractController;

class ImportController extends AbstractController
{
    public function importSimple(Request $request): Response
    {
        $body = $request->getContent();

        // ruleid: vygl.php.symfony.xxe-xml-load
        $xml = simplexml_load_string($body, 'SimpleXMLElement', LIBXML_NOENT);

        return new Response('imported');
    }

    public function importDom(Request $request): Response
    {
        $body = $request->getContent();
        $doc = new DOMDocument();

        // ruleid: vygl.php.symfony.xxe-xml-load
        $doc->loadXML($body, LIBXML_NOENT | LIBXML_DTDLOAD);

        return new Response('imported');
    }

    public function safe(Request $request): Response
    {
        $body = $request->getContent();

        // ok: vygl.php.symfony.xxe-xml-load
        $xml = simplexml_load_string($body);

        return new Response('imported');
    }
}
