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

    // Set by the web server, not by the client.
    public function pingServerSetKey(Request $request): Response
    {
        $host = $_SERVER['DOCUMENT_ROOT'];

        // ok: vygl.php.symfony.process-command-injection
        $process = Process::fromShellCommandline('ping -c 1 ' . $host);
        $process->run();

        return new Response($process->getOutput());
    }

    // A request header is client input.
    public function pingClientHeaderKey(Request $request): Response
    {
        $host = $_SERVER['HTTP_X_ORIGINAL_URL'];

        // ruleid: vygl.php.symfony.process-command-injection
        $process = Process::fromShellCommandline('ping -c 1 ' . $host);
        $process->run();

        return new Response($process->getOutput());
    }

    // A parameter declared with a request type is request data under any name.
    public function pingTypedOtherName(Request $incoming): Response
    {
        $host = $incoming->query->get('host');

        // ruleid: vygl.php.symfony.process-command-injection
        $process = Process::fromShellCommandline('ping -c 1 ' . $host);
        $process->run();

        return new Response($process->getOutput());
    }

    // A registry / container / cache accessor is not request data.
    public function pingNonRequestReceiver(Request $request): Response
    {
        $host = $this->registry->query->get('host');

        // ok: vygl.php.symfony.process-command-injection
        $process = Process::fromShellCommandline('ping -c 1 ' . $host);
        $process->run();

        return new Response($process->getOutput());
    }

    // A request object held in a local under another name is still request data.
    public function pingRequestHeldInLocal(Request $request): Response
    {
        $held = $this->requestStack->getCurrentRequest();

        $host = $held->query->get('host');

        // ruleid: vygl.php.symfony.process-command-injection
        $process = Process::fromShellCommandline('ping -c 1 ' . $host);
        $process->run();

        return new Response($process->getOutput());
    }

    // So is the request resolved from the container by its service name.
    public function pingRequestFromContainer(Request $request): Response
    {
        $host = app('request')->query->get('host');

        // ruleid: vygl.php.symfony.process-command-injection
        $process = Process::fromShellCommandline('ping -c 1 ' . $host);
        $process->run();

        return new Response($process->getOutput());
    }

    // A local assigned from something that is not a request stays untracked.
    public function pingRegistryHeldInLocal(Request $request): Response
    {
        $held = $this->registry;

        $host = $held->query->get('host');

        // ok: vygl.php.symfony.process-command-injection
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
