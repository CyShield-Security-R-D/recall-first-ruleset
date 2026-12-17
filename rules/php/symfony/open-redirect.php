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
