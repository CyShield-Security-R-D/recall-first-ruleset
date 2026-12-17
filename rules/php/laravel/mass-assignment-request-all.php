<?php

namespace App\Http\Controllers;

use App\Models\User;
use Illuminate\Http\Request;

class UserController extends Controller
{
    public function store(Request $request)
    {
        // ruleid: vygl.php.laravel.mass-assignment-request-all
        $user = User::create($request->all());

        return $user;
    }

    public function update(Request $request, User $user)
    {
        // ruleid: vygl.php.laravel.mass-assignment-request-all
        $user->update($request->all());

        return $user;
    }

    public function quickCreate()
    {
        // ruleid: vygl.php.laravel.mass-assignment-request-all
        return User::create(request()->all());
    }

    public function safeOnly(Request $request)
    {
        // ok: vygl.php.laravel.mass-assignment-request-all
        $user = User::create($request->only(['name', 'email']));

        return $user;
    }

    public function safeValidated(Request $request)
    {
        $data = $request->validate([
            'name' => 'required|string',
            'email' => 'required|email',
        ]);

        // ok: vygl.php.laravel.mass-assignment-request-all
        $user = User::create($data);

        return $user;
    }
}
