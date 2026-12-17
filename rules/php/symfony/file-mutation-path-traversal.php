<?php

namespace App\Controller;

use Symfony\Component\HttpFoundation\Request;
use Symfony\Component\HttpFoundation\Response;
use Symfony\Component\Filesystem\Filesystem;
use Symfony\Bundle\FrameworkBundle\Controller\AbstractController;

class FileWriteController extends AbstractController
{
    public function write(Request $request): Response
    {
        $path = $request->query->get('file');

        // ruleid: vygl.php.symfony.file-mutation-path-traversal
        file_put_contents('/var/data/' . $path, 'content');

        return new Response('ok');
    }

    public function delete(Request $request): Response
    {
        $name = $request->request->get('file');

        // ruleid: vygl.php.symfony.file-mutation-path-traversal
        unlink('/var/uploads/' . $name);

        return new Response('ok');
    }

    public function rename(Request $request): Response
    {
        $src = $request->query->get('src');
        $dst = $request->query->get('dst');

        // ruleid: vygl.php.symfony.file-mutation-path-traversal
        rename('/var/uploads/' . $src, '/var/uploads/' . $dst);

        return new Response('ok');
    }

    public function mkdir(Request $request): Response
    {
        $dir = $request->request->get('dir');

        // ruleid: vygl.php.symfony.file-mutation-path-traversal
        mkdir('/var/data/' . $dir, 0755, true);

        return new Response('ok');
    }

    public function fsDump(Request $request): Response
    {
        $fs = new Filesystem();
        $path = $request->query->get('dest');

        // ruleid: vygl.php.symfony.file-mutation-path-traversal
        $fs->dumpFile('/var/exports/' . $path, 'data');

        return new Response('ok');
    }

    public function fsAppend(Request $request): Response
    {
        $fs = new Filesystem();
        $log = $request->request->get('log');

        // ruleid: vygl.php.symfony.file-mutation-path-traversal
        $fs->appendToFile('/var/logs/' . $log, 'entry');

        return new Response('ok');
    }

    public function fsRemove(Request $request): Response
    {
        $fs = new Filesystem();
        $file = $request->attributes->get('file');

        // ruleid: vygl.php.symfony.file-mutation-path-traversal
        $fs->remove('/var/uploads/' . $file);

        return new Response('ok');
    }

    public function fsCopy(Request $request): Response
    {
        $fs = new Filesystem();
        $src = $request->query->get('src');

        // ruleid: vygl.php.symfony.file-mutation-path-traversal
        $fs->copy('/var/uploads/' . $src, '/var/backup/' . $src);

        return new Response('ok');
    }

    public function fsSymlink(Request $request): Response
    {
        $fs = new Filesystem();
        $target = $request->request->get('target');

        // ruleid: vygl.php.symfony.file-mutation-path-traversal
        $fs->symlink($target, '/var/www/links/link');

        return new Response('ok');
    }

    public function cookieDelete(Request $request): Response
    {
        $file = $request->cookies->get('tmp');

        // ruleid: vygl.php.symfony.file-mutation-path-traversal
        unlink('/var/tmp/' . $file);

        return new Response('ok');
    }

    public function headerWrite(Request $request): Response
    {
        $path = $request->headers->get('X-Dest');

        // ruleid: vygl.php.symfony.file-mutation-path-traversal
        file_put_contents('/var/data/' . $path, 'data');

        return new Response('ok');
    }

    public function postGlobal(Request $request): Response
    {
        // ruleid: vygl.php.symfony.file-mutation-path-traversal
        unlink('/var/uploads/' . $_POST['file']);

        return new Response('ok');
    }

    public function safe(Request $request): Response
    {
        // ok: vygl.php.symfony.file-mutation-path-traversal
        file_put_contents('/var/data/report.json', 'static');

        return new Response('ok');
    }

    public function safeBasename(Request $request): Response
    {
        $name = basename($request->query->get('file'));

        // ok: vygl.php.symfony.file-mutation-path-traversal
        unlink('/var/uploads/' . $name);

        return new Response('ok');
    }
}
