<?php

namespace App\Controller;

use Symfony\Component\HttpFoundation\Request;
use Symfony\Component\HttpFoundation\Response;
use Symfony\Bundle\FrameworkBundle\Controller\AbstractController;

class CalcController extends AbstractController
{
    public function compute(Request $request): Response
    {
        $expr = $request->query->get('expr');

        // ruleid: vygl.php.symfony.code-injection-eval
        eval('$result = ' . $expr . ';');

        return new Response('done');
    }

    public function check(Request $request): Response
    {
        $cond = $request->request->get('cond');

        // ruleid: vygl.php.symfony.code-injection-eval
        assert($cond);

        return new Response('ok');
    }

    public function safe(Request $request): Response
    {
        $op = $request->query->get('op');
        $result = match ($op) {
            'inc' => 1 + 1,
            'dec' => 1 - 1,
            default => 0,
        };

        // ok: vygl.php.symfony.code-injection-eval
        return new Response((string) $result);
    }
}
