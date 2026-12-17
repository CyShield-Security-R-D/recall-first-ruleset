<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use Illuminate\Support\Facades\Storage;
use Illuminate\Support\Facades\File;

class FileController extends Controller
{
    public function show(Request $request)
    {
        $file = $request->input('file');

        // ruleid: vygl.php.laravel.storage-path-traversal
        return Storage::get('uploads/' . $file);
    }

    // Set by the web server, not by the client.
    public function showServerSetKey(Request $request)
    {
        $file = $_SERVER['DOCUMENT_ROOT'];

        // ok: vygl.php.laravel.storage-path-traversal
        return Storage::get('uploads/' . $file);
    }

    // A request header is client input.
    public function showClientHeaderKey(Request $request)
    {
        $file = $_SERVER['HTTP_X_ORIGINAL_URL'];

        // ruleid: vygl.php.laravel.storage-path-traversal
        return Storage::get('uploads/' . $file);
    }

    // A parameter declared with a request type is request data under any name.
    public function showTypedOtherName(Request $incoming)
    {
        $file = $incoming->input('file');

        // ruleid: vygl.php.laravel.storage-path-traversal
        return Storage::get('uploads/' . $file);
    }

    // A registry / container / cache accessor is not request data.
    public function showNonRequestReceiver(Request $request)
    {
        $file = $this->registry->input('file');

        // ok: vygl.php.laravel.storage-path-traversal
        return Storage::get('uploads/' . $file);
    }

    // A request object held in a local under another name is still request data.
    public function showRequestHeldInLocal(Request $request)
    {
        $held = $this->requestStack->getCurrentRequest();

        $file = $held->input('file');

        // ruleid: vygl.php.laravel.storage-path-traversal
        return Storage::get('uploads/' . $file);
    }

    // So is the request resolved from the container by its service name.
    public function showRequestFromContainer(Request $request)
    {
        $file = app('request')->input('file');

        // ruleid: vygl.php.laravel.storage-path-traversal
        return Storage::get('uploads/' . $file);
    }

    // A local assigned from something that is not a request stays untracked.
    public function showRegistryHeldInLocal(Request $request)
    {
        $held = $this->registry;

        $file = $held->input('file');

        // ok: vygl.php.laravel.storage-path-traversal
        return Storage::get('uploads/' . $file);
    }

    public function download(Request $request)
    {
        // ruleid: vygl.php.laravel.storage-path-traversal
        return Storage::download($request->query('path'));
    }

    public function remove(Request $request)
    {
        $name = $request->input('name');

        // ruleid: vygl.php.laravel.storage-path-traversal
        Storage::disk('local')->delete($name);
    }

    public function move(Request $request)
    {
        $src = $request->input('src');

        // ruleid: vygl.php.laravel.storage-path-traversal
        Storage::move($src, 'archive/' . $src);
    }

    public function copy(Request $request)
    {
        // ruleid: vygl.php.laravel.storage-path-traversal
        Storage::copy($request->post('from'), 'backup/file.txt');
    }

    public function readStream(Request $request)
    {
        $path = $request->route('path');

        // ruleid: vygl.php.laravel.storage-path-traversal
        $stream = Storage::readStream($path);
    }

    public function append(Request $request)
    {
        // ruleid: vygl.php.laravel.storage-path-traversal
        Storage::disk('local')->append($request->input('log'), 'new entry');
    }

    public function fileGet(Request $request)
    {
        $name = $request->input('name');

        // ruleid: vygl.php.laravel.storage-path-traversal
        $data = File::get('/var/data/' . $name);
    }

    public function fileDelete(Request $request)
    {
        // ruleid: vygl.php.laravel.storage-path-traversal
        File::delete('/uploads/' . $request->input('file'));
    }

    public function rawGet(Request $request)
    {
        // ruleid: vygl.php.laravel.storage-path-traversal
        $data = file_get_contents('/data/' . $request->input('doc'));
    }

    public function rawOpen(Request $request)
    {
        // ruleid: vygl.php.laravel.storage-path-traversal
        $fh = fopen('/var/uploads/' . $request->input('name'), 'r');
    }

    public function cookieSource(Request $request)
    {
        $path = $request->cookie('pref_file');

        // ruleid: vygl.php.laravel.storage-path-traversal
        return Storage::get('prefs/' . $path);
    }

    public function serverSource()
    {
        // ruleid: vygl.php.laravel.storage-path-traversal
        return Storage::get($_SERVER['REQUEST_URI']);
    }

    public function safeBasename(Request $request)
    {
        $file = basename($request->input('file'));

        // ok: vygl.php.laravel.storage-path-traversal
        return Storage::get('uploads/' . $file);
    }

    public function safeStatic(Request $request)
    {
        // ok: vygl.php.laravel.storage-path-traversal
        return Storage::get('uploads/report.pdf');
    }
}

function laravel_storage_path_traversal_upload_tmp_name(): void
{
    // the server-generated temporary path is not attacker-controlled
    // ok: vygl.php.laravel.storage-path-traversal
    fopen($_FILES['doc']['tmp_name'], 'rb');

    $upload = $_FILES['doc'];
    // ok: vygl.php.laravel.storage-path-traversal
    fopen($upload['tmp_name'], 'rb');

    // the client-supplied file name is
    // ruleid: vygl.php.laravel.storage-path-traversal
    fopen('/var/app/uploads/' . $_FILES['doc']['name'], 'rb');
}

function laravel_storage_path_traversal_tainted_content_fixed_path(): void
{
    // tainted content written to a fixed path is not path traversal
    // ok: vygl.php.laravel.storage-path-traversal
    Storage::put('reports/latest.txt', $_POST['body']);

    // ruleid: vygl.php.laravel.storage-path-traversal
    Storage::put('reports/' . $_POST['name'], 'x');
}

function laravel_storage_path_traversal_tmp_name_key_outside_files(): void
{
    // a 'tmp_name' key read from $_POST is ordinary client input, not PHP's upload path
    // ruleid: vygl.php.laravel.storage-path-traversal
    fopen($_POST['doc']['tmp_name'], 'rb');

    foreach ($_FILES as $upload) {
        // ok: vygl.php.laravel.storage-path-traversal
        fopen($upload['tmp_name'], 'rb');
    }
}
