<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;

class Account extends Model
{
    // ruleid: vygl.php.laravel.model-guarded-empty
    protected $guarded = [];
}

class Profile extends Model
{
    // ok: vygl.php.laravel.model-guarded-empty
    protected $fillable = ['name', 'bio', 'avatar'];
}

class Setting extends Model
{
    // ok: vygl.php.laravel.model-guarded-empty
    protected $guarded = ['id', 'is_admin'];
}
