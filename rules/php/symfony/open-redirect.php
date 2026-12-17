<?php

namespace App\Controller;

use Symfony\Component\HttpFoundation\Request;
use Symfony\Component\HttpFoundation\RedirectResponse;
use Symfony\Bundle\FrameworkBundle\Controller\AbstractController;

class LoginRedirectController extends AbstractController
{
    public function afterLogin(Request $request): RedirectResponse
    {
        $next = $request->query->get('next');

        // ruleid: vygl.php.symfony.open-redirect
        return new RedirectResponse($next);
    }

    // A parameter declared with a request type is request data under any name.
    public function afterLoginTypedOtherName(Request $incoming): RedirectResponse
    {
        $next = $incoming->query->get('next');

        // ruleid: vygl.php.symfony.open-redirect
        return new RedirectResponse($next);
    }

    // A registry / container / cache accessor is not request data.
    public function afterLoginNonRequestReceiver(Request $request): RedirectResponse
    {
        $next = $this->registry->query->get('next');

        // ok: vygl.php.symfony.open-redirect
        return new RedirectResponse($next);
    }

    // A request object held in a local under another name is still request data.
    public function afterLoginRequestHeldInLocal(Request $request): RedirectResponse
    {
        $held = $this->requestStack->getCurrentRequest();

        $next = $held->query->get('next');

        // ruleid: vygl.php.symfony.open-redirect
        return new RedirectResponse($next);
    }

    // So is the request resolved from the container by its service name.
    public function afterLoginRequestFromContainer(Request $request): RedirectResponse
    {
        $next = app('request')->query->get('next');

        // ruleid: vygl.php.symfony.open-redirect
        return new RedirectResponse($next);
    }

    // A local assigned from something that is not a request stays untracked.
    public function afterLoginRegistryHeldInLocal(Request $request): RedirectResponse
    {
        $held = $this->registry;

        $next = $held->query->get('next');

        // ok: vygl.php.symfony.open-redirect
        return new RedirectResponse($next);
    }

    public function go(Request $request): RedirectResponse
    {
        $url = $request->request->get('url');

        // ruleid: vygl.php.symfony.open-redirect
        return $this->redirect($url);
    }

    public function safeRoute(Request $request): RedirectResponse
    {
        // ok: vygl.php.symfony.open-redirect
        return $this->redirectToRoute('dashboard');
    }

    public function safeStatic(Request $request): RedirectResponse
    {
        // ok: vygl.php.symfony.open-redirect
        return new RedirectResponse('/dashboard');
    }
}
