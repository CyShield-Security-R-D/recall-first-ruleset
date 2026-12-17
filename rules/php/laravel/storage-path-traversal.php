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
