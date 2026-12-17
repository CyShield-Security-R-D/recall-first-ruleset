<?php

// ruleid: vygl.php.laravel.hardcoded-secret-config
$stripe = ['driver' => 'stripe', 'secret' => 'sk_live_51HxXxXxXxXxXxXxXxX'];

// ruleid: vygl.php.laravel.hardcoded-secret-config
$mailgun = ['domain' => 'mg.example.com', 'api_key' => 'key-9f8e7d6c5b4a3210fe'];

// ruleid: vygl.php.laravel.hardcoded-secret-config
$db = ['host' => 'localhost', 'password' => 'SuperSecretP@ssw0rd'];

// ok: vygl.php.laravel.hardcoded-secret-config
$pusher = ['key' => env('PUSHER_APP_KEY'), 'secret' => env('PUSHER_APP_SECRET')];

// ok: vygl.php.laravel.hardcoded-secret-config
$short = ['key' => 'x'];
