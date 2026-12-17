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

    // A parameter declared with a request type is request data under any name.
    public function writeTypedOtherName(Request $incoming): Response
    {
        $path = $incoming->query->get('file');

        // ruleid: vygl.php.symfony.file-mutation-path-traversal
        file_put_contents('/var/data/' . $path, 'content');

        return new Response('ok');
    }

    // A registry / container / cache accessor is not request data.
    public function writeNonRequestReceiver(Request $request): Response
    {
        $path = $this->registry->query->get('file');

        // ok: vygl.php.symfony.file-mutation-path-traversal
        file_put_contents('/var/data/' . $path, 'content');

        return new Response('ok');
    }

    // A request object held in a local under another name is still request data.
    public function writeRequestHeldInLocal(Request $request): Response
    {
        $held = $this->requestStack->getCurrentRequest();

        $path = $held->query->get('file');

        // ruleid: vygl.php.symfony.file-mutation-path-traversal
        file_put_contents('/var/data/' . $path, 'content');

        return new Response('ok');
    }

    // So is the request resolved from the container by its service name.
    public function writeRequestFromContainer(Request $request): Response
    {
        $path = app('request')->query->get('file');

        // ruleid: vygl.php.symfony.file-mutation-path-traversal
        file_put_contents('/var/data/' . $path, 'content');

        return new Response('ok');
    }

    // A local assigned from something that is not a request stays untracked.
    public function writeRegistryHeldInLocal(Request $request): Response
    {
        $held = $this->registry;

        $path = $held->query->get('file');

        // ok: vygl.php.symfony.file-mutation-path-traversal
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

    // Set by the web server, not by the client.
    public function postGlobalServerSetKey(Request $request): Response
    {
        // ok: vygl.php.symfony.file-mutation-path-traversal
        unlink('/var/uploads/' . $_SERVER['DOCUMENT_ROOT']);

        return new Response('ok');
    }

    // A request header is client input.
    public function postGlobalClientHeaderKey(Request $request): Response
    {
        // ruleid: vygl.php.symfony.file-mutation-path-traversal
        unlink('/var/uploads/' . $_SERVER['HTTP_X_ORIGINAL_URL']);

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

function symfony_file_mutation_path_traversal_realpath_containment(string $base): void
{
    $real = realpath($base . '/' . $_GET['file']);
    if ($real === false || strpos($real, $base . DIRECTORY_SEPARATOR) !== 0) {
        http_response_code(403);
        exit;
    }
    // ok: vygl.php.symfony.file-mutation-path-traversal
    unlink($real);
}

function symfony_file_mutation_path_traversal_realpath_containment_starts_with(string $base): void
{
    $real = realpath($base . '/' . $_GET['file']);
    if (!str_starts_with($real, $base . DIRECTORY_SEPARATOR)) {
        throw new RuntimeException('outside base');
    }
    // ok: vygl.php.symfony.file-mutation-path-traversal
    unlink($real);
}

function symfony_file_mutation_path_traversal_prefix_test_without_realpath(string $base): void
{
    // a prefix test on the raw string does not stop /base/../../etc/passwd
    $path = $base . '/' . $_GET['file'];
    if (strpos($path, $base) !== 0) {
        exit;
    }
    // ruleid: vygl.php.symfony.file-mutation-path-traversal
    unlink($path);
}

function symfony_file_mutation_path_traversal_realpath_without_exit(string $base): void
{
    $real = realpath($base . '/' . $_GET['file']);
    if (strpos($real, $base) !== 0) {
        error_log('outside base');
    }
    // ruleid: vygl.php.symfony.file-mutation-path-traversal
    unlink($real);
}

function symfony_file_mutation_path_traversal_upload_tmp_name(): void
{
    // the server-generated temporary path is not attacker-controlled
    // ok: vygl.php.symfony.file-mutation-path-traversal
    move_uploaded_file($_FILES['doc']['tmp_name'], '/var/app/uploads/fixed.bin');

    $upload = $_FILES['doc'];
    // ok: vygl.php.symfony.file-mutation-path-traversal
    move_uploaded_file($upload['tmp_name'], '/var/app/uploads/fixed.bin');

    // the client-supplied file name is
    // ruleid: vygl.php.symfony.file-mutation-path-traversal
    move_uploaded_file($_FILES['doc']['tmp_name'], '/var/app/uploads/' . $_FILES['doc']['name']);
}

function symfony_file_mutation_path_traversal_tainted_content_fixed_path(): void
{
    // tainted content written to a fixed path is not path traversal
    // ok: vygl.php.symfony.file-mutation-path-traversal
    file_put_contents('reports/latest.txt', $_POST['body']);

    // ruleid: vygl.php.symfony.file-mutation-path-traversal
    file_put_contents('reports/' . $_POST['name'], 'x');
}

function symfony_file_mutation_path_traversal_realpath_containment_inside_and(string $base, bool $isAdmin): void
{
    // the exit is skipped when the other operand is false: not a containment guard
    $real = realpath($base . '/' . $_GET['file']);
    if (strpos($real, $base . DIRECTORY_SEPARATOR) !== 0 && !$isAdmin) {
        exit;
    }
    // ruleid: vygl.php.symfony.file-mutation-path-traversal
    unlink($real);
}

function symfony_file_mutation_path_traversal_realpath_containment_negated(string $base): void
{
    // inverted test: the exit runs for paths INSIDE the base
    $real = realpath($base . '/' . $_GET['file']);
    if (!(strpos($real, $base . DIRECTORY_SEPARATOR) !== 0)) {
        exit;
    }
    // ruleid: vygl.php.symfony.file-mutation-path-traversal
    unlink($real);
}

function symfony_file_mutation_path_traversal_realpath_containment_or_arm(string $base): void
{
    $real = realpath($base . '/' . $_GET['file']);
    if (!$real || strncmp($real, $base . DIRECTORY_SEPARATOR, strlen($base) + 1) !== 0) {
        return;
    }
    // ok: vygl.php.symfony.file-mutation-path-traversal
    unlink($real);
}

function symfony_file_mutation_path_traversal_tmp_name_key_outside_files(): void
{
    // a 'tmp_name' key read from $_POST is ordinary client input, not PHP's upload path
    // ruleid: vygl.php.symfony.file-mutation-path-traversal
    move_uploaded_file($_POST['doc']['tmp_name'], '/var/app/uploads/fixed.bin');

    foreach ($_FILES as $upload) {
        // ok: vygl.php.symfony.file-mutation-path-traversal
        move_uploaded_file($upload['tmp_name'], '/var/app/uploads/fixed.bin');
    }
}
