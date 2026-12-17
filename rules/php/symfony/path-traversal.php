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

    // A parameter declared with a request type is request data under any name.
    public function readTypedOtherName(Request $incoming): Response
    {
        $name = $incoming->query->get('file');

        // ruleid: vygl.php.symfony.path-traversal
        $data = file_get_contents('/var/data/' . $name);

        return new Response($data);
    }

    // A registry / container / cache accessor is not request data.
    public function readNonRequestReceiver(Request $request): Response
    {
        $name = $this->registry->query->get('file');

        // ok: vygl.php.symfony.path-traversal
        $data = file_get_contents('/var/data/' . $name);

        return new Response($data);
    }

    // A request object held in a local under another name is still request data.
    public function readRequestHeldInLocal(Request $request): Response
    {
        $held = $this->requestStack->getCurrentRequest();

        $name = $held->query->get('file');

        // ruleid: vygl.php.symfony.path-traversal
        $data = file_get_contents('/var/data/' . $name);

        return new Response($data);
    }

    // So is the request resolved from the container by its service name.
    public function readRequestFromContainer(Request $request): Response
    {
        $name = app('request')->query->get('file');

        // ruleid: vygl.php.symfony.path-traversal
        $data = file_get_contents('/var/data/' . $name);

        return new Response($data);
    }

    // A local assigned from something that is not a request stays untracked.
    public function readRegistryHeldInLocal(Request $request): Response
    {
        $held = $this->registry;

        $name = $held->query->get('file');

        // ok: vygl.php.symfony.path-traversal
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

    // Set by the web server, not by the client.
    public function postGlobalServerSetKey(Request $request): Response
    {
        // ok: vygl.php.symfony.path-traversal
        $data = file_get_contents('/var/' . $_SERVER['DOCUMENT_ROOT']);
        return new Response($data);
    }

    // A request header is client input.
    public function postGlobalClientHeaderKey(Request $request): Response
    {
        // ruleid: vygl.php.symfony.path-traversal
        $data = file_get_contents('/var/' . $_SERVER['HTTP_X_ORIGINAL_URL']);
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

function symfony_path_traversal_realpath_containment(string $base): void
{
    $real = realpath($base . '/' . $_GET['file']);
    if ($real === false || strpos($real, $base . DIRECTORY_SEPARATOR) !== 0) {
        http_response_code(403);
        exit;
    }
    // ok: vygl.php.symfony.path-traversal
    readfile($real);
}

function symfony_path_traversal_realpath_containment_starts_with(string $base): void
{
    $real = realpath($base . '/' . $_GET['file']);
    if (!str_starts_with($real, $base . DIRECTORY_SEPARATOR)) {
        throw new RuntimeException('outside base');
    }
    // ok: vygl.php.symfony.path-traversal
    readfile($real);
}

function symfony_path_traversal_prefix_test_without_realpath(string $base): void
{
    // a prefix test on the raw string does not stop /base/../../etc/passwd
    $path = $base . '/' . $_GET['file'];
    if (strpos($path, $base) !== 0) {
        exit;
    }
    // ruleid: vygl.php.symfony.path-traversal
    readfile($path);
}

function symfony_path_traversal_realpath_without_exit(string $base): void
{
    $real = realpath($base . '/' . $_GET['file']);
    if (strpos($real, $base) !== 0) {
        error_log('outside base');
    }
    // ruleid: vygl.php.symfony.path-traversal
    readfile($real);
}

function symfony_path_traversal_upload_tmp_name(): void
{
    // the server-generated temporary path is not attacker-controlled
    // ok: vygl.php.symfony.path-traversal
    copy($_FILES['doc']['tmp_name'], '/var/app/uploads/fixed.bin');

    $upload = $_FILES['doc'];
    // ok: vygl.php.symfony.path-traversal
    copy($upload['tmp_name'], '/var/app/uploads/fixed.bin');

    // the client-supplied file name is
    // ruleid: vygl.php.symfony.path-traversal
    copy($_FILES['doc']['tmp_name'], '/var/app/uploads/' . $_FILES['doc']['name']);
}

function symfony_path_traversal_tainted_content_fixed_path(): void
{
    // tainted content written to a fixed path is not path traversal
    // ok: vygl.php.symfony.path-traversal
    file_put_contents('reports/latest.txt', $_POST['body']);

    // ruleid: vygl.php.symfony.path-traversal
    file_put_contents('reports/' . $_POST['name'], 'x');
}

function symfony_path_traversal_realpath_containment_inside_and(string $base, bool $isAdmin): void
{
    // the exit is skipped when the other operand is false: not a containment guard
    $real = realpath($base . '/' . $_GET['file']);
    if (strpos($real, $base . DIRECTORY_SEPARATOR) !== 0 && !$isAdmin) {
        exit;
    }
    // ruleid: vygl.php.symfony.path-traversal
    readfile($real);
}

function symfony_path_traversal_realpath_containment_negated(string $base): void
{
    // inverted test: the exit runs for paths INSIDE the base
    $real = realpath($base . '/' . $_GET['file']);
    if (!(strpos($real, $base . DIRECTORY_SEPARATOR) !== 0)) {
        exit;
    }
    // ruleid: vygl.php.symfony.path-traversal
    readfile($real);
}

function symfony_path_traversal_realpath_containment_or_arm(string $base): void
{
    $real = realpath($base . '/' . $_GET['file']);
    if (!$real || strncmp($real, $base . DIRECTORY_SEPARATOR, strlen($base) + 1) !== 0) {
        return;
    }
    // ok: vygl.php.symfony.path-traversal
    readfile($real);
}

function symfony_path_traversal_tmp_name_key_outside_files(): void
{
    // a 'tmp_name' key read from $_POST is ordinary client input, not PHP's upload path
    // ruleid: vygl.php.symfony.path-traversal
    copy($_POST['doc']['tmp_name'], '/var/app/uploads/fixed.bin');

    foreach ($_FILES as $upload) {
        // ok: vygl.php.symfony.path-traversal
        copy($upload['tmp_name'], '/var/app/uploads/fixed.bin');
    }
}
