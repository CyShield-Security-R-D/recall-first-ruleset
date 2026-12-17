<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use Illuminate\Support\Facades\Hash;

class AuthController extends Controller
{
    public function register(Request $request)
    {
        $password = $request->input('password');

        // ruleid: vygl.php.laravel.weak-password-hash
        $stored = md5($password);

        return $stored;
    }

    public function legacy(Request $request)
    {
        $userPassword = $request->input('password');

        // ruleid: vygl.php.laravel.weak-password-hash
        $stored = sha1($userPassword);

        return $stored;
    }

    public function token($secretToken)
    {
        // ruleid: vygl.php.laravel.weak-password-hash
        return hash("md5", $secretToken);
    }

    public function safeBcrypt(Request $request)
    {
        $password = $request->input('password');

        // ok: vygl.php.laravel.weak-password-hash
        $stored = Hash::make($password);

        return $stored;
    }

    public function checksum($fileContents)
    {
        // ok: vygl.php.laravel.weak-password-hash
        return md5($fileContents);
    }
}
