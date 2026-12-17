<?php

namespace App\Controller;

use Twig\Environment;
use Symfony\Component\HttpFoundation\Request;
use Symfony\Component\HttpFoundation\Response;
use Symfony\Bundle\FrameworkBundle\Controller\AbstractController;

class PreviewController extends AbstractController
{
    public function preview(Request $request, Environment $twig): Response
    {
        $tpl = $request->request->get('template');

        // ruleid: vygl.php.symfony.twig-ssti
        $template = $twig->createTemplate('Hello ' . $tpl);

        return new Response($template->render([]));
    }

    // A parameter declared with a request type is request data under any name.
    public function previewTypedOtherName(Request $incoming, Environment $twig): Response
    {
        $tpl = $incoming->request->get('template');

        // ruleid: vygl.php.symfony.twig-ssti
        $template = $twig->createTemplate('Hello ' . $tpl);

        return new Response($template->render([]));
    }

    // A registry / container / cache accessor is not request data.
    public function previewNonRequestReceiver(Request $request, Environment $twig): Response
    {
        $tpl = $this->registry->get('template');

        // ok: vygl.php.symfony.twig-ssti
        $template = $twig->createTemplate('Hello ' . $tpl);

        return new Response($template->render([]));
    }

    // A request object held in a local under another name is still request data.
    public function previewRequestHeldInLocal(Request $request, Environment $twig): Response
    {
        $held = $this->requestStack->getCurrentRequest();

        $tpl = $held->get('template');

        // ruleid: vygl.php.symfony.twig-ssti
        $template = $twig->createTemplate('Hello ' . $tpl);

        return new Response($template->render([]));
    }

    // So is the request resolved from the container by its service name.
    public function previewRequestFromContainer(Request $request, Environment $twig): Response
    {
        $tpl = app('request')->get('template');

        // ruleid: vygl.php.symfony.twig-ssti
        $template = $twig->createTemplate('Hello ' . $tpl);

        return new Response($template->render([]));
    }

    // A local assigned from something that is not a request stays untracked.
    public function previewRegistryHeldInLocal(Request $request, Environment $twig): Response
    {
        $held = $this->registry;

        $tpl = $held->get('template');

        // ok: vygl.php.symfony.twig-ssti
        $template = $twig->createTemplate('Hello ' . $tpl);

        return new Response($template->render([]));
    }

    public function renderDynamic(Request $request, Environment $twig): Response
    {
        $name = $request->query->get('layout');

        // ruleid: vygl.php.symfony.twig-ssti
        return new Response($twig->render($name, []));
    }

    public function safe(Request $request, Environment $twig): Response
    {
        $name = $request->query->get('name');

        // ok: vygl.php.symfony.twig-ssti
        return new Response($twig->render('greeting.html.twig', ['name' => $name]));
    }
}
