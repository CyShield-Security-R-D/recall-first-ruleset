<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use Illuminate\Support\Facades\Process;
use Symfony\Component\Process\Process as SymfonyProcess;

class ToolController extends Controller
{
    public function ping(Request $request)
    {
        $host = $request->input('host');

        // ruleid: vygl.php.laravel.command-injection
        $out = shell_exec('ping -c 1 ' . $host);

        return $out;
    }

    // Set by the web server, not by the client.
    public function pingServerSetKey(Request $request)
    {
        $host = $_SERVER['DOCUMENT_ROOT'];

        // ok: vygl.php.laravel.command-injection
        $out = shell_exec('ping -c 1 ' . $host);

        return $out;
    }

    // A request header is client input.
    public function pingClientHeaderKey(Request $request)
    {
        $host = $_SERVER['HTTP_X_ORIGINAL_URL'];

        // ruleid: vygl.php.laravel.command-injection
        $out = shell_exec('ping -c 1 ' . $host);

        return $out;
    }

    // A parameter declared with a request type is request data under any name.
    public function pingTypedOtherName(Request $incoming)
    {
        $host = $incoming->input('host');

        // ruleid: vygl.php.laravel.command-injection
        $out = shell_exec('ping -c 1 ' . $host);

        return $out;
    }

    // A registry / container / cache accessor is not request data.
    public function pingNonRequestReceiver(Request $request)
    {
        $host = $this->registry->input('host');

        // ok: vygl.php.laravel.command-injection
        $out = shell_exec('ping -c 1 ' . $host);

        return $out;
    }

    // A request object held in a local under another name is still request data.
    public function pingRequestHeldInLocal(Request $request)
    {
        $held = $this->requestStack->getCurrentRequest();

        $host = $held->input('host');

        // ruleid: vygl.php.laravel.command-injection
        $out = shell_exec('ping -c 1 ' . $host);

        return $out;
    }

    // So is the request resolved from the container by its service name.
    public function pingRequestFromContainer(Request $request)
    {
        $host = app('request')->input('host');

        // ruleid: vygl.php.laravel.command-injection
        $out = shell_exec('ping -c 1 ' . $host);

        return $out;
    }

    // A local assigned from something that is not a request stays untracked.
    public function pingRegistryHeldInLocal(Request $request)
    {
        $held = $this->registry;

        $host = $held->input('host');

        // ok: vygl.php.laravel.command-injection
        $out = shell_exec('ping -c 1 ' . $host);

        return $out;
    }

    public function convert(Request $request)
    {
        // ruleid: vygl.php.laravel.command-injection
        exec('convert ' . $request->query('file') . ' out.png');
    }

    public function lookup(Request $request)
    {
        $domain = $request->get('domain');

        // ruleid: vygl.php.laravel.command-injection
        system('whois ' . $domain);
    }

    public function passthruSink(Request $request)
    {
        // ruleid: vygl.php.laravel.command-injection
        passthru('ls ' . $request->post('path'));
    }

    public function popenSink(Request $request)
    {
        // ruleid: vygl.php.laravel.command-injection
        $fh = popen('cat ' . $request->get('file'), 'r');
    }

    public function pcntlSink(Request $request)
    {
        // ruleid: vygl.php.laravel.command-injection
        pcntl_exec($request->input('bin'), []);
    }

    public function laravelProcessRun(Request $request)
    {
        $cmd = $request->input('cmd');

        // ruleid: vygl.php.laravel.command-injection
        Process::run('git clone ' . $cmd);
    }

    public function laravelProcessCommand(Request $request)
    {
        $branch = $request->query('branch');

        // ruleid: vygl.php.laravel.command-injection
        Process::command('git checkout ' . $branch)->run();
    }

    public function cookieSink(Request $request)
    {
        $val = $request->cookie('session_id');

        // ruleid: vygl.php.laravel.command-injection
        exec('lookup ' . $val);
    }

    public function safeEscaped(Request $request)
    {
        $host = escapeshellarg($request->input('host'));

        // ok: vygl.php.laravel.command-injection
        $out = shell_exec('ping -c 1 ' . $host);

        return $out;
    }

    public function safeArrayProcess(Request $request)
    {
        $host = $request->input('host');

        // ok: vygl.php.laravel.command-injection
        $proc = new SymfonyProcess(['ping', '-c', '1', $host]);
        $proc->run();

        return $proc->getOutput();
    }

    public function safeStatic()
    {
        // ok: vygl.php.laravel.command-injection
        exec('uptime');
    }
}
