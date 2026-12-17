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

    // A parameter declared with a request type is request data under any name.
    public function computeTypedOtherName(Request $incoming): Response
    {
        $expr = $incoming->query->get('expr');

        // ruleid: vygl.php.symfony.code-injection-eval
        eval('$result = ' . $expr . ';');

        return new Response('done');
    }

    // A registry / container / cache accessor is not request data.
    public function computeNonRequestReceiver(Request $request): Response
    {
        $expr = $this->registry->query->get('expr');

        // ok: vygl.php.symfony.code-injection-eval
        eval('$result = ' . $expr . ';');

        return new Response('done');
    }

    // A request object held in a local under another name is still request data.
    public function computeRequestHeldInLocal(Request $request): Response
    {
        $held = $this->requestStack->getCurrentRequest();

        $expr = $held->query->get('expr');

        // ruleid: vygl.php.symfony.code-injection-eval
        eval('$result = ' . $expr . ';');

        return new Response('done');
    }

    // So is the request resolved from the container by its service name.
    public function computeRequestFromContainer(Request $request): Response
    {
        $expr = app('request')->query->get('expr');

        // ruleid: vygl.php.symfony.code-injection-eval
        eval('$result = ' . $expr . ';');

        return new Response('done');
    }

    // A local assigned from something that is not a request stays untracked.
    public function computeRegistryHeldInLocal(Request $request): Response
    {
        $held = $this->registry;

        $expr = $held->query->get('expr');

        // ok: vygl.php.symfony.code-injection-eval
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
