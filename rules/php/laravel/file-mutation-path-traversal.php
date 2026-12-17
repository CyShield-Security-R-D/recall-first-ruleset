<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use Illuminate\Support\Facades\Storage;
use Illuminate\Support\Facades\File;

class MutationController extends Controller
{
    public function store(Request $request)
    {
        $path = $request->input('path');

        // ruleid: vygl.php.laravel.file-mutation-path-traversal
        Storage::put('uploads/' . $path, $request->getContent());
    }

    // A parameter declared with a request type is request data under any name.
    public function storeTypedOtherName(Request $incoming)
    {
        $path = $incoming->input('path');

        // ruleid: vygl.php.laravel.file-mutation-path-traversal
        Storage::put('uploads/' . $path, $incoming->getContent());
    }

    // A registry / container / cache accessor is not request data.
    public function storeNonRequestReceiver(Request $request)
    {
        $path = $this->registry->input('path');

        // ok: vygl.php.laravel.file-mutation-path-traversal
        Storage::put('uploads/' . $path, $this->registry->getContent());
    }

    // A request object held in a local under another name is still request data.
    public function storeRequestHeldInLocal(Request $request)
    {
        $held = $this->requestStack->getCurrentRequest();

        $path = $held->input('path');

        // ruleid: vygl.php.laravel.file-mutation-path-traversal
        Storage::put('uploads/' . $path, $held->getContent());
    }

    // So is the request resolved from the container by its service name.
    public function storeRequestFromContainer(Request $request)
    {
        $path = app('request')->input('path');

        // ruleid: vygl.php.laravel.file-mutation-path-traversal
        Storage::put('uploads/' . $path, app('request')->getContent());
    }

    // A local assigned from something that is not a request stays untracked.
    public function storeRegistryHeldInLocal(Request $request)
    {
        $held = $this->registry;

        $path = $held->input('path');

        // ok: vygl.php.laravel.file-mutation-path-traversal
        Storage::put('uploads/' . $path, $held->getContent());
    }

    public function remove(Request $request)
    {
        $name = $request->input('name');

        // ruleid: vygl.php.laravel.file-mutation-path-traversal
        Storage::delete($name);
    }

    public function move(Request $request)
    {
        $src = $request->input('src');
        $dst = $request->input('dst');

        // ruleid: vygl.php.laravel.file-mutation-path-traversal
        Storage::move($src, $dst);
    }

    public function copy(Request $request)
    {
        $src = $request->query('src');

        // ruleid: vygl.php.laravel.file-mutation-path-traversal
        Storage::copy($src, 'backup/' . $src);
    }

    public function diskDelete(Request $request)
    {
        $name = $request->input('file');

        // ruleid: vygl.php.laravel.file-mutation-path-traversal
        Storage::disk('local')->delete('uploads/' . $name);
    }

    public function append(Request $request)
    {
        $log = $request->input('log');

        // ruleid: vygl.php.laravel.file-mutation-path-traversal
        Storage::disk('local')->append($log, 'entry');
    }

    public function fileMove(Request $request)
    {
        $name = $request->input('file');

        // ruleid: vygl.php.laravel.file-mutation-path-traversal
        File::move('/var/uploads/' . $name, '/var/archive/' . $name);
    }

    public function fileDelete(Request $request)
    {
        $path = $request->post('file');

        // ruleid: vygl.php.laravel.file-mutation-path-traversal
        File::delete('/var/uploads/' . $path);
    }

    public function rawWrite(Request $request)
    {
        $path = $request->input('dest');

        // ruleid: vygl.php.laravel.file-mutation-path-traversal
        file_put_contents('/var/data/' . $path, 'content');
    }

    public function rawUnlink(Request $request)
    {
        // ruleid: vygl.php.laravel.file-mutation-path-traversal
        unlink('/var/uploads/' . $request->input('file'));
    }

    public function moveUpload(Request $request)
    {
        $dest = $request->input('dest');

        // ruleid: vygl.php.laravel.file-mutation-path-traversal
        move_uploaded_file($_FILES['file']['tmp_name'], '/var/uploads/' . $dest);
    }

    public function cookieSource(Request $request)
    {
        $path = $request->cookie('tmp_path');

        // ruleid: vygl.php.laravel.file-mutation-path-traversal
        Storage::delete($path);
    }

    public function safeBasename(Request $request)
    {
        $name = basename($request->input('file'));

        // ok: vygl.php.laravel.file-mutation-path-traversal
        Storage::delete('uploads/' . $name);
    }

    public function safeStatic()
    {
        // ok: vygl.php.laravel.file-mutation-path-traversal
        Storage::delete('temp/old_export.csv');
    }
}

function laravel_file_mutation_path_traversal_realpath_containment(string $base): void
{
    $real = realpath($base . '/' . $_GET['file']);
    if ($real === false || strpos($real, $base . DIRECTORY_SEPARATOR) !== 0) {
        http_response_code(403);
        exit;
    }
    // ok: vygl.php.laravel.file-mutation-path-traversal
    unlink($real);
}

function laravel_file_mutation_path_traversal_realpath_containment_starts_with(string $base): void
{
    $real = realpath($base . '/' . $_GET['file']);
    if (!str_starts_with($real, $base . DIRECTORY_SEPARATOR)) {
        throw new RuntimeException('outside base');
    }
    // ok: vygl.php.laravel.file-mutation-path-traversal
    unlink($real);
}

function laravel_file_mutation_path_traversal_prefix_test_without_realpath(string $base): void
{
    // a prefix test on the raw string does not stop /base/../../etc/passwd
    $path = $base . '/' . $_GET['file'];
    if (strpos($path, $base) !== 0) {
        exit;
    }
    // ruleid: vygl.php.laravel.file-mutation-path-traversal
    unlink($path);
}

// Set by the web server, not by the client.
function laravel_file_mutation_path_traversal_prefix_test_without_realpathServerSetKey(string $base): void
{
    // a prefix test on the raw string does not stop /base/../../etc/passwd
    $path = $base . '/' . $_SERVER['DOCUMENT_ROOT'];
    if (strpos($path, $base) !== 0) {
        exit;
    }
    // ok: vygl.php.laravel.file-mutation-path-traversal
    unlink($path);
}

// A request header is client input.
function laravel_file_mutation_path_traversal_prefix_test_without_realpathClientHeaderKey(string $base): void
{
    // a prefix test on the raw string does not stop /base/../../etc/passwd
    $path = $base . '/' . $_SERVER['HTTP_X_ORIGINAL_URL'];
    if (strpos($path, $base) !== 0) {
        exit;
    }
    // ruleid: vygl.php.laravel.file-mutation-path-traversal
    unlink($path);
}

function laravel_file_mutation_path_traversal_realpath_without_exit(string $base): void
{
    $real = realpath($base . '/' . $_GET['file']);
    if (strpos($real, $base) !== 0) {
        error_log('outside base');
    }
    // ruleid: vygl.php.laravel.file-mutation-path-traversal
    unlink($real);
}

function laravel_file_mutation_path_traversal_upload_tmp_name(): void
{
    // the server-generated temporary path is not attacker-controlled
    // ok: vygl.php.laravel.file-mutation-path-traversal
    move_uploaded_file($_FILES['doc']['tmp_name'], '/var/app/uploads/fixed.bin');

    $upload = $_FILES['doc'];
    // ok: vygl.php.laravel.file-mutation-path-traversal
    move_uploaded_file($upload['tmp_name'], '/var/app/uploads/fixed.bin');

    // the client-supplied file name is
    // ruleid: vygl.php.laravel.file-mutation-path-traversal
    move_uploaded_file($_FILES['doc']['tmp_name'], '/var/app/uploads/' . $_FILES['doc']['name']);
}

function laravel_file_mutation_path_traversal_tainted_content_fixed_path(): void
{
    // tainted content written to a fixed path is not path traversal
    // ok: vygl.php.laravel.file-mutation-path-traversal
    Storage::put('reports/latest.txt', $_POST['body']);

    // ruleid: vygl.php.laravel.file-mutation-path-traversal
    Storage::put('reports/' . $_POST['name'], 'x');
}

function laravel_file_mutation_path_traversal_realpath_containment_inside_and(string $base, bool $isAdmin): void
{
    // the exit is skipped when the other operand is false: not a containment guard
    $real = realpath($base . '/' . $_GET['file']);
    if (strpos($real, $base . DIRECTORY_SEPARATOR) !== 0 && !$isAdmin) {
        exit;
    }
    // ruleid: vygl.php.laravel.file-mutation-path-traversal
    unlink($real);
}

function laravel_file_mutation_path_traversal_realpath_containment_negated(string $base): void
{
    // inverted test: the exit runs for paths INSIDE the base
    $real = realpath($base . '/' . $_GET['file']);
    if (!(strpos($real, $base . DIRECTORY_SEPARATOR) !== 0)) {
        exit;
    }
    // ruleid: vygl.php.laravel.file-mutation-path-traversal
    unlink($real);
}

function laravel_file_mutation_path_traversal_realpath_containment_or_arm(string $base): void
{
    $real = realpath($base . '/' . $_GET['file']);
    if (!$real || strncmp($real, $base . DIRECTORY_SEPARATOR, strlen($base) + 1) !== 0) {
        return;
    }
    // ok: vygl.php.laravel.file-mutation-path-traversal
    unlink($real);
}

function laravel_file_mutation_path_traversal_tmp_name_key_outside_files(): void
{
    // a 'tmp_name' key read from $_POST is ordinary client input, not PHP's upload path
    // ruleid: vygl.php.laravel.file-mutation-path-traversal
    move_uploaded_file($_POST['doc']['tmp_name'], '/var/app/uploads/fixed.bin');

    foreach ($_FILES as $upload) {
        // ok: vygl.php.laravel.file-mutation-path-traversal
        move_uploaded_file($upload['tmp_name'], '/var/app/uploads/fixed.bin');
    }
}
