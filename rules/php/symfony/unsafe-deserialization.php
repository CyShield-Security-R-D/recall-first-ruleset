<?php

namespace App\Controller;

use Symfony\Component\HttpFoundation\Request;
use Symfony\Component\HttpFoundation\Response;
use Symfony\Bundle\FrameworkBundle\Controller\AbstractController;

class StateController extends AbstractController
{
    public function restore(Request $request): Response
    {
        $blob = $request->cookies->get('state');

        // ruleid: vygl.php.symfony.unsafe-deserialization
        $state = unserialize($blob);

        return new Response('restored');
    }

    public function load(Request $request): Response
    {
        $payload = $request->request->get('data');

        // ruleid: vygl.php.symfony.unsafe-deserialization
        $obj = unserialize($payload, ['allowed_classes' => true]);

        return new Response('loaded');
    }

    public function safe(Request $request): Response
    {
        $payload = $request->request->get('data');

        // ok: vygl.php.symfony.unsafe-deserialization
        $obj = json_decode($payload, true);

        return new Response('loaded');
    }

    public function classesDisabled(Request $request): Response
    {
        $payload = $request->request->get('data');

        // ok: vygl.php.symfony.unsafe-deserialization
        $data = unserialize($payload, ['allowed_classes' => false]);

        // ok: vygl.php.symfony.unsafe-deserialization
        $more = unserialize($payload, ["allowed_classes" => false, 'max_depth' => 8]);

        // ruleid: vygl.php.symfony.unsafe-deserialization
        $some = unserialize($payload, ['allowed_classes' => [Gadget::class]]);

        return new Response('loaded');
    }
}
