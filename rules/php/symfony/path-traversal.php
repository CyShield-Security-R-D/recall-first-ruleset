<?php

namespace App\Controller;

use Symfony\Component\HttpFoundation\Request;
use Symfony\Component\HttpFoundation\Response;
use Symfony\Component\HttpFoundation\BinaryFileResponse;
use Symfony\Component\Filesystem\Filesystem;
use Symfony\Bundle\FrameworkBundle\Controller\AbstractController;

class DownloadController extends AbstractController
{
    public function read(Request $request): Response
    {
        $name = $request->query->get('file');

        // ruleid: vygl.php.symfony.path-traversal
        $data = file_get_contents('/var/data/' . $name);

        return new Response($data);
    }

    public function download(Request $request): BinaryFileResponse
    {
        $name = $request->query->get('file');

        // ruleid: vygl.php.symfony.path-traversal
        return new BinaryFileResponse('/var/uploads/' . $name);
    }

    public function open(Request $request): Response
    {
        $name = $request->request->get('log');

        // ruleid: vygl.php.symfony.path-traversal
        $fh = fopen('/var/logs/' . $name, 'r');

        return new Response('ok');
    }

    public function readLines(Request $request): Response
    {
        $path = $request->attributes->get('path');

        // ruleid: vygl.php.symfony.path-traversal
        $lines = file('/var/data/' . $path);

        return new Response(implode('', $lines));
    }

    public function delete(Request $request): Response
    {
        $name = $request->query->get('file');

        // ruleid: vygl.php.symfony.path-traversal
        unlink('/var/uploads/' . $name);

        return new Response('deleted');
    }

    public function write(Request $request): Response
    {
        $path = $request->request->get('path');

        // ruleid: vygl.php.symfony.path-traversal
        file_put_contents('/var/data/' . $path, 'data');

        return new Response('saved');
    }

    public function makeDir(Request $request): Response
    {
        $dir = $request->query->get('dir');

        // ruleid: vygl.php.symfony.path-traversal
        mkdir('/var/app/' . $dir, 0755, true);

        return new Response('ok');
    }

    public function fsRemove(Request $request): Response
    {
        $fs = new Filesystem();
        $path = $request->query->get('file');

        // ruleid: vygl.php.symfony.path-traversal
        $fs->remove('/var/uploads/' . $path);

        return new Response('ok');
    }

    public function fsDump(Request $request): Response
    {
        $fs = new Filesystem();
        $path = $request->request->get('dest');

        // ruleid: vygl.php.symfony.path-traversal
        $fs->dumpFile('/var/exports/' . $path, 'content');

        return new Response('ok');
    }

    public function cookie(Request $request): Response
    {
        $name = $request->cookies->get('file');

        // ruleid: vygl.php.symfony.path-traversal
        $data = file_get_contents('/var/data/' . $name);

        return new Response($data);
    }

    public function header(Request $request): Response
    {
        $name = $request->headers->get('X-File');

        // ruleid: vygl.php.symfony.path-traversal
        return new BinaryFileResponse('/var/files/' . $name);
    }

    public function postGlobal(Request $request): Response
    {
        // ruleid: vygl.php.symfony.path-traversal
        $data = file_get_contents('/var/' . $_POST['doc']);
        return new Response($data);
    }

    public function safe(Request $request): Response
    {
        // ok: vygl.php.symfony.path-traversal
        $data = file_get_contents('/var/data/terms.pdf');

        return new Response($data);
    }

    public function safeBasename(Request $request): Response
    {
        $name = basename($request->query->get('file'));

        // ok: vygl.php.symfony.path-traversal
        return new BinaryFileResponse('/var/uploads/' . $name);
    }
}
