<?php

namespace App\Controller;

use Symfony\Component\Process\Process;
use Symfony\Component\HttpFoundation\Request;
use Symfony\Component\HttpFoundation\Response;
use Symfony\Bundle\FrameworkBundle\Controller\AbstractController;

class ConvertController extends AbstractController
{
    public function ping(Request $request): Response
    {
        $host = $request->query->get('host');

        // ruleid: vygl.php.symfony.process-command-injection
        $process = Process::fromShellCommandline('ping -c 1 ' . $host);
        $process->run();

        return new Response($process->getOutput());
    }

    public function backup(Request $request): Response
    {
        $name = $request->request->get('name');

        // ruleid: vygl.php.symfony.process-command-injection
        shell_exec('tar czf /backups/' . $name . '.tgz /data');

        return new Response('ok');
    }

    public function passthruSink(Request $request): Response
    {
        $path = $request->query->get('path');

        // ruleid: vygl.php.symfony.process-command-injection
        passthru('ls -la ' . $path);

        return new Response('ok');
    }

    public function popenSink(Request $request): Response
    {
        $file = $request->request->get('file');

        // ruleid: vygl.php.symfony.process-command-injection
        $fh = popen('cat ' . $file, 'r');

        return new Response('ok');
    }

    public function pcntlSink(Request $request): Response
    {
        $bin = $request->get('bin');

        // ruleid: vygl.php.symfony.process-command-injection
        pcntl_exec($bin, []);

        return new Response('ok');
    }

    public function cookieSource(Request $request): Response
    {
        $token = $request->cookies->get('session');

        // ruleid: vygl.php.symfony.process-command-injection
        exec('validate ' . $token);

        return new Response('ok');
    }

    public function headerSource(Request $request): Response
    {
        $ua = $request->headers->get('User-Agent');

        // ruleid: vygl.php.symfony.process-command-injection
        system('log-ua ' . $ua);

        return new Response('ok');
    }

    public function safe(Request $request): Response
    {
        $host = $request->query->get('host');

        // ok: vygl.php.symfony.process-command-injection
        $process = new Process(['ping', '-c', '1', $host]);
        $process->run();

        return new Response($process->getOutput());
    }

    public function safeEscaped(Request $request): Response
    {
        $name = escapeshellarg($request->request->get('name'));

        // ok: vygl.php.symfony.process-command-injection
        shell_exec('tar czf /backups/' . $name . '.tgz /data');

        return new Response('ok');
    }
}
