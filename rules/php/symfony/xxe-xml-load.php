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

    // A parameter declared with a request type is request data under any name.
    public function importSimpleTypedOtherName(Request $incoming): Response
    {
        $body = $incoming->getContent();

        // ruleid: vygl.php.symfony.xxe-xml-load
        $xml = simplexml_load_string($body, 'SimpleXMLElement', LIBXML_NOENT);

        return new Response('imported');
    }

    // A registry / container / cache accessor is not request data.
    public function importSimpleNonRequestReceiver(Request $request): Response
    {
        $body = $this->registry->getContent();

        // ok: vygl.php.symfony.xxe-xml-load
        $xml = simplexml_load_string($body, 'SimpleXMLElement', LIBXML_NOENT);

        return new Response('imported');
    }

    // A request object held in a local under another name is still request data.
    public function importSimpleRequestHeldInLocal(Request $request): Response
    {
        $held = $this->requestStack->getCurrentRequest();

        $body = $held->getContent();

        // ruleid: vygl.php.symfony.xxe-xml-load
        $xml = simplexml_load_string($body, 'SimpleXMLElement', LIBXML_NOENT);

        return new Response('imported');
    }

    // So is the request resolved from the container by its service name.
    public function importSimpleRequestFromContainer(Request $request): Response
    {
        $body = app('request')->getContent();

        // ruleid: vygl.php.symfony.xxe-xml-load
        $xml = simplexml_load_string($body, 'SimpleXMLElement', LIBXML_NOENT);

        return new Response('imported');
    }

    // A local assigned from something that is not a request stays untracked.
    public function importSimpleRegistryHeldInLocal(Request $request): Response
    {
        $held = $this->registry;

        $body = $held->getContent();

        // ok: vygl.php.symfony.xxe-xml-load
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

    public function importDomQualifiedFlag(Request $request): Response
    {
        $doc = new DOMDocument();

        // fully-qualified constant, DTD loading only
        // ruleid: vygl.php.symfony.xxe-xml-load
        $doc->loadXML($request->getContent(), \LIBXML_DTDLOAD | \LIBXML_NONET);

        // ruleid: vygl.php.symfony.xxe-xml-load
        $xml = simplexml_load_string($request->getContent(), 'SimpleXMLElement', LIBXML_NOCDATA | LIBXML_NOENT);

        return new Response('imported');
    }

    public function safeFlags(Request $request): Response
    {
        $doc = new DOMDocument();

        // flags that do not enable entity substitution or DTD loading
        // ok: vygl.php.symfony.xxe-xml-load
        $doc->loadXML($request->getContent(), LIBXML_NONET | LIBXML_NOCDATA);

        // ok: vygl.php.symfony.xxe-xml-load
        $xml = simplexml_load_string($request->getContent(), 'SimpleXMLElement', LIBXML_NOCDATA);

        // a flag that is being cleared does not enable entity substitution
        // ok: vygl.php.symfony.xxe-xml-load
        $doc->loadXML($request->getContent(), $this->options & ~LIBXML_NOENT);

        // ... but clearing one flag while setting the other still does
        // ruleid: vygl.php.symfony.xxe-xml-load
        $doc->loadXML($request->getContent(), ($this->options & ~LIBXML_NOENT) | LIBXML_DTDLOAD);

        // the tainted value is not the document: a trusted document parsed with NOENT
        // ok: vygl.php.symfony.xxe-xml-load
        $cfg = simplexml_load_string(file_get_contents(__DIR__ . '/schema.xml'), $request->query->get('cls'), LIBXML_NOENT);

        return new Response('imported');
    }
}
