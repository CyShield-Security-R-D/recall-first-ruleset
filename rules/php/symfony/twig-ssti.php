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
