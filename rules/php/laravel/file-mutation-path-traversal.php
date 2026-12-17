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
